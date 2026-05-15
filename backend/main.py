"""
API Principal del Sistema de Clasificación Clínica Inicial
FastAPI Backend
"""
from fastapi import FastAPI, UploadFile, File, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import List, Optional
import pandas as pd
import io
import json

# Importaciones locales
import models
import schemas
import crud
from database import engine, get_db, init_db
from data_cleaning import limpiar_y_preparar_dataset
from classification_engine import clasificar_registro

# Crear tablas en la base de datos
models.Base.metadata.create_all(bind=engine)

# Crear aplicación FastAPI
app = FastAPI(
    title="Sistema de Clasificación Clínica Inicial",
    description="Sistema automatizado de priorización de pacientes en consulta externa",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite y React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Inicializar base de datos al arrancar"""
    init_db()
    print("✅ Base de datos inicializada")


@app.get("/")
def read_root():
    """Endpoint raíz"""
    return {
        "mensaje": "Sistema de Clasificación Clínica Inicial - API v1.0",
        "documentacion": "/docs",
        "estado": "activo"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


# ==================== ENDPOINTS DE CARGA DE DATOS ====================

@app.post("/api/upload", response_model=schemas.UploadResponse)
async def upload_dataset(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Cargar y procesar dataset (CSV o Excel)
    """
    try:
        # Validar tipo de archivo
        if not (file.filename.endswith('.csv') or file.filename.endswith('.xlsx') or file.filename.endswith('.xls')):
            raise HTTPException(status_code=400, detail="Solo se aceptan archivos CSV o Excel")
        
        # Leer archivo
        contents = await file.read()
        
        if file.filename.endswith('.csv'):
            df = pd.read_csv(io.BytesIO(contents))
        else:
            df = pd.read_excel(io.BytesIO(contents))
        
        # Registrar en auditoría
        crud.registrar_auditoria(
            db=db,
            accion="cargar_dataset",
            resultado="en_proceso",
            detalles=f"Archivo: {file.filename}, Registros: {len(df)}"
        )
        
        # Limpiar y preparar datos
        registros_limpios, stats_limpieza = limpiar_y_preparar_dataset(df)
        
        registros_exitosos = 0
        registros_fallidos = 0
        errores = []
        
        # Procesar cada registro
        for idx, registro_data in enumerate(registros_limpios):
            try:
                # Crear registro en BD
                registro = crud.crear_registro_clinico(db, registro_data)
                
                # Clasificar registro
                resultado_clasificacion = clasificar_registro(registro_data)
                
                # Guardar clasificación
                clasificacion_data = {
                    "prioridad": resultado_clasificacion["prioridad"],
                    "nivel_confianza": resultado_clasificacion["nivel_confianza"],
                    "motivos": resultado_clasificacion["motivos"],
                    "accion_sugerida": resultado_clasificacion["accion_sugerida"],
                    "version_algoritmo": resultado_clasificacion["version_algoritmo"]
                }
                
                crud.crear_clasificacion(db, registro.id, clasificacion_data)
                registros_exitosos += 1
                
            except Exception as e:
                registros_fallidos += 1
                errores.append(f"Registro {idx + 1}: {str(e)}")
        
        # Registrar resultado final en auditoría
        crud.registrar_auditoria(
            db=db,
            accion="cargar_dataset",
            resultado="exitoso" if registros_fallidos == 0 else "parcial",
            detalles=f"Exitosos: {registros_exitosos}, Fallidos: {registros_fallidos}"
        )
        
        return schemas.UploadResponse(
            mensaje=f"Procesamiento completado. {registros_exitosos} registros clasificados exitosamente.",
            registros_procesados=len(registros_limpios),
            registros_exitosos=registros_exitosos,
            registros_fallidos=registros_fallidos,
            errores=errores[:10]  # Primeros 10 errores
        )
        
    except Exception as e:
        # Registrar error en auditoría
        crud.registrar_auditoria(
            db=db,
            accion="cargar_dataset",
            resultado="fallido",
            detalles=str(e)
        )
        raise HTTPException(status_code=500, detail=f"Error procesando archivo: {str(e)}")


# ==================== ENDPOINTS DE REGISTROS ====================

@app.get("/api/registros", response_model=List[schemas.RegistroConClasificacion])
def listar_registros(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    prioridad: Optional[str] = Query(None, regex="^(alta|media|baja)$"),
    db: Session = Depends(get_db)
):
    """
    Obtener lista de registros con sus clasificaciones
    """
    if prioridad:
        registros = crud.obtener_registros_con_clasificacion(db, prioridad=prioridad, skip=skip, limit=limit)
    else:
        registros = crud.obtener_registros(db, skip=skip, limit=limit)
    
    # Convertir a schema con clasificación
    resultado = []
    for reg in registros:
        reg_dict = schemas.RegistroClinicoResponse.from_orm(reg).dict()
        
        if reg.clasificacion:
            # Parsear motivos si es string JSON
            clasificacion_dict = schemas.ClasificacionResponse.from_orm(reg.clasificacion).dict()
            if isinstance(clasificacion_dict['motivos'], str):
                try:
                    clasificacion_dict['motivos'] = json.loads(clasificacion_dict['motivos'])
                except:
                    clasificacion_dict['motivos'] = []
            
            reg_dict['clasificacion'] = clasificacion_dict
        else:
            reg_dict['clasificacion'] = None
        
        resultado.append(reg_dict)
    
    return resultado


@app.get("/api/registros/{registro_id}", response_model=schemas.RegistroConClasificacion)
def obtener_registro_detalle(
    registro_id: int,
    db: Session = Depends(get_db)
):
    """
    Obtener detalle de un registro específico
    """
    registro = crud.obtener_registro(db, registro_id)
    if not registro:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    
    reg_dict = schemas.RegistroClinicoResponse.from_orm(registro).dict()
    
    if registro.clasificacion:
        clasificacion_dict = schemas.ClasificacionResponse.from_orm(registro.clasificacion).dict()
        if isinstance(clasificacion_dict['motivos'], str):
            try:
                clasificacion_dict['motivos'] = json.loads(clasificacion_dict['motivos'])
            except:
                clasificacion_dict['motivos'] = []
        reg_dict['clasificacion'] = clasificacion_dict
    else:
        reg_dict['clasificacion'] = None
    
    return reg_dict


# ==================== ENDPOINTS DE ESTADÍSTICAS ====================

@app.get("/api/estadisticas", response_model=schemas.EstadisticasDashboard)
def obtener_estadisticas_dashboard(db: Session = Depends(get_db)):
    """
    Obtener estadísticas para el dashboard
    """
    return crud.obtener_estadisticas(db)


# ==================== ENDPOINTS DE CLASIFICACIÓN ====================

@app.post("/api/clasificar")
def clasificar_registro_manual(
    registro: schemas.RegistroClinicoCreate,
    db: Session = Depends(get_db)
):
    """
    Clasificar un registro individual manualmente
    """
    try:
        # Crear registro
        registro_data = registro.dict()
        registro_db = crud.crear_registro_clinico(db, registro_data)
        
        # Clasificar
        resultado_clasificacion = clasificar_registro(registro_data)
        
        # Guardar clasificación
        clasificacion_data = {
            "prioridad": resultado_clasificacion["prioridad"],
            "nivel_confianza": resultado_clasificacion["nivel_confianza"],
            "motivos": resultado_clasificacion["motivos"],
            "accion_sugerida": resultado_clasificacion["accion_sugerida"],
            "version_algoritmo": resultado_clasificacion["version_algoritmo"]
        }
        
        clasificacion = crud.crear_clasificacion(db, registro_db.id, clasificacion_data)
        
        # Registrar en auditoría
        crud.registrar_auditoria(
            db=db,
            accion="clasificar_manual",
            resultado="exitoso",
            registro_id=registro_db.id
        )
        
        return {
            "mensaje": "Clasificación exitosa",
            "registro_id": registro_db.id,
            "clasificacion": resultado_clasificacion
        }
        
    except Exception as e:
        crud.registrar_auditoria(
            db=db,
            accion="clasificar_manual",
            resultado="fallido",
            detalles=str(e)
        )
        raise HTTPException(status_code=500, detail=f"Error en clasificación: {str(e)}")


# ==================== ENDPOINTS DE EXPORTACIÓN ====================

@app.get("/api/exportar/csv")
def exportar_csv(db: Session = Depends(get_db)):
    """
    Exportar todos los registros clasificados a CSV
    """
    try:
        # Obtener datos
        registros = crud.obtener_registros_para_exportacion(db)
        
        if not registros:
            raise HTTPException(status_code=404, detail="No hay registros para exportar")
        
        # Crear DataFrame
        df = pd.DataFrame(registros)
        
        # Convertir a CSV
        output = io.StringIO()
        df.to_csv(output, index=False, encoding='utf-8-sig')
        output.seek(0)
        
        # Registrar en auditoría
        crud.registrar_auditoria(
            db=db,
            accion="exportar_csv",
            resultado="exitoso",
            detalles=f"Registros exportados: {len(registros)}"
        )
        
        return StreamingResponse(
            iter([output.getvalue()]),
            media_type="text/csv",
            headers={
                "Content-Disposition": f"attachment; filename=clasificacion_clinica_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv"
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error exportando CSV: {str(e)}")


@app.get("/api/exportar/excel")
def exportar_excel(db: Session = Depends(get_db)):
    """
    Exportar todos los registros clasificados a Excel
    """
    try:
        # Obtener datos
        registros = crud.obtener_registros_para_exportacion(db)
        
        if not registros:
            raise HTTPException(status_code=404, detail="No hay registros para exportar")
        
        # Crear DataFrame
        df = pd.DataFrame(registros)
        
        # Convertir a Excel
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Clasificación Clínica', index=False)
        output.seek(0)
        
        # Registrar en auditoría
        crud.registrar_auditoria(
            db=db,
            accion="exportar_excel",
            resultado="exitoso",
            detalles=f"Registros exportados: {len(registros)}"
        )
        
        return StreamingResponse(
            output,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={
                "Content-Disposition": f"attachment; filename=clasificacion_clinica_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error exportando Excel: {str(e)}")


# ==================== ENDPOINTS DE REGLAS CLÍNICAS ====================

@app.get("/api/reglas", response_model=List[schemas.ReglaClinicaResponse])
def listar_reglas(db: Session = Depends(get_db)):
    """
    Obtener todas las reglas clínicas activas
    """
    return crud.obtener_reglas_activas(db)


@app.post("/api/reglas", response_model=schemas.ReglaClinicaResponse)
def crear_regla(
    regla: schemas.ReglaClinicaBase,
    db: Session = Depends(get_db)
):
    """
    Crear nueva regla clínica
    """
    try:
        return crud.crear_regla_clinica(db, regla)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error creando regla: {str(e)}")


# ==================== ENDPOINTS DE AUDITORÍA ====================

@app.get("/api/auditoria")
def obtener_auditoria(
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """
    Obtener registros de auditoría
    """
    registros = crud.obtener_auditoria(db, limit=limit)
    return registros


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
