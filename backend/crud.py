"""
Operaciones CRUD (Create, Read, Update, Delete) para la base de datos
"""
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional, Dict
import models
import schemas
import json
from datetime import datetime


# ==================== REGISTROS CLÍNICOS ====================

def crear_registro_clinico(db: Session, registro_data: Dict) -> models.RegistroClinico:
    """Crear un nuevo registro clínico"""
    registro = models.RegistroClinico(**registro_data)
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


def obtener_registro(db: Session, registro_id: int) -> Optional[models.RegistroClinico]:
    """Obtener un registro por ID"""
    return db.query(models.RegistroClinico).filter(models.RegistroClinico.id == registro_id).first()


def obtener_registros(db: Session, skip: int = 0, limit: int = 100) -> List[models.RegistroClinico]:
    """Obtener lista de registros"""
    return db.query(models.RegistroClinico).offset(skip).limit(limit).all()


def contar_registros(db: Session) -> int:
    """Contar total de registros"""
    return db.query(models.RegistroClinico).count()


# ==================== CLASIFICACIONES ====================

def crear_clasificacion(db: Session, registro_id: int, clasificacion_data: Dict) -> models.Clasificacion:
    """Crear una nueva clasificación para un registro"""
    # Convertir motivos a JSON string si es lista
    if isinstance(clasificacion_data.get('motivos'), list):
        clasificacion_data['motivos'] = json.dumps(clasificacion_data['motivos'], ensure_ascii=False)
    
    clasificacion = models.Clasificacion(
        registro_id=registro_id,
        **clasificacion_data
    )
    db.add(clasificacion)
    db.commit()
    db.refresh(clasificacion)
    return clasificacion


def obtener_clasificacion_por_registro(db: Session, registro_id: int) -> Optional[models.Clasificacion]:
    """Obtener clasificación de un registro"""
    return db.query(models.Clasificacion).filter(models.Clasificacion.registro_id == registro_id).first()


def obtener_registros_con_clasificacion(
    db: Session, 
    prioridad: Optional[str] = None,
    skip: int = 0, 
    limit: int = 100
) -> List[models.RegistroClinico]:
    """Obtener registros con sus clasificaciones, opcionalmente filtrados por prioridad"""
    query = db.query(models.RegistroClinico).join(models.Clasificacion)
    
    if prioridad:
        query = query.filter(models.Clasificacion.prioridad == prioridad)
    
    return query.offset(skip).limit(limit).all()


# ==================== ESTADÍSTICAS ====================

def obtener_estadisticas(db: Session) -> schemas.EstadisticasDashboard:
    """Obtener estadísticas generales del sistema"""
    # Total de registros
    total_registros = db.query(models.RegistroClinico).count()
    
    # Clasificaciones por prioridad
    prioridad_alta = db.query(models.Clasificacion).filter(
        models.Clasificacion.prioridad == "alta"
    ).count()
    
    prioridad_media = db.query(models.Clasificacion).filter(
        models.Clasificacion.prioridad == "media"
    ).count()
    
    prioridad_baja = db.query(models.Clasificacion).filter(
        models.Clasificacion.prioridad == "baja"
    ).count()
    
    # Porcentajes de calidad de datos
    registros_completos = db.query(models.RegistroClinico).filter(
        models.RegistroClinico.datos_completos == 1
    ).count()
    
    registros_inconsistentes = db.query(models.RegistroClinico).filter(
        models.RegistroClinico.datos_inconsistentes == 1
    ).count()
    
    porcentaje_completos = (registros_completos / total_registros * 100) if total_registros > 0 else 0
    porcentaje_inconsistentes = (registros_inconsistentes / total_registros * 100) if total_registros > 0 else 0
    
    # Promedios
    promedio_imc = db.query(func.avg(models.RegistroClinico.imc)).scalar()
    promedio_presion_sistolica = db.query(func.avg(models.RegistroClinico.presion_sistolica)).scalar()
    promedio_glucosa = db.query(func.avg(models.RegistroClinico.glucosa)).scalar()
    
    return schemas.EstadisticasDashboard(
        total_registros=total_registros,
        prioridad_alta=prioridad_alta,
        prioridad_media=prioridad_media,
        prioridad_baja=prioridad_baja,
        porcentaje_datos_completos=round(porcentaje_completos, 2),
        porcentaje_datos_inconsistentes=round(porcentaje_inconsistentes, 2),
        promedio_imc=round(promedio_imc, 2) if promedio_imc else None,
        promedio_presion_sistolica=round(promedio_presion_sistolica, 2) if promedio_presion_sistolica else None,
        promedio_glucosa=round(promedio_glucosa, 2) if promedio_glucosa else None
    )


# ==================== REGLAS CLÍNICAS ====================

def crear_regla_clinica(db: Session, regla: schemas.ReglaClinicaBase) -> models.ReglaClinica:
    """Crear una nueva regla clínica"""
    db_regla = models.ReglaClinica(**regla.dict())
    db.add(db_regla)
    db.commit()
    db.refresh(db_regla)
    return db_regla


def obtener_reglas_activas(db: Session) -> List[models.ReglaClinica]:
    """Obtener todas las reglas clínicas activas"""
    return db.query(models.ReglaClinica).filter(models.ReglaClinica.activa == 1).all()


def obtener_regla(db: Session, regla_id: int) -> Optional[models.ReglaClinica]:
    """Obtener una regla por ID"""
    return db.query(models.ReglaClinica).filter(models.ReglaClinica.id == regla_id).first()


def actualizar_regla(db: Session, regla_id: int, regla_data: Dict) -> Optional[models.ReglaClinica]:
    """Actualizar una regla clínica"""
    regla = obtener_regla(db, regla_id)
    if regla:
        for key, value in regla_data.items():
            setattr(regla, key, value)
        db.commit()
        db.refresh(regla)
    return regla


def desactivar_regla(db: Session, regla_id: int) -> bool:
    """Desactivar una regla clínica"""
    regla = obtener_regla(db, regla_id)
    if regla:
        regla.activa = 0
        db.commit()
        return True
    return False


# ==================== AUDITORÍA ====================

def registrar_auditoria(
    db: Session,
    accion: str,
    resultado: str,
    detalles: Optional[str] = None,
    registro_id: Optional[int] = None
) -> models.AuditoriaRegistro:
    """Registrar una acción en la auditoría"""
    auditoria = models.AuditoriaRegistro(
        registro_id=registro_id,
        accion=accion,
        resultado=resultado,
        detalles=detalles
    )
    db.add(auditoria)
    db.commit()
    db.refresh(auditoria)
    return auditoria


def obtener_auditoria(db: Session, limit: int = 100) -> List[models.AuditoriaRegistro]:
    """Obtener registros de auditoría"""
    return db.query(models.AuditoriaRegistro).order_by(
        models.AuditoriaRegistro.fecha.desc()
    ).limit(limit).all()


# ==================== EXPORTACIÓN ====================

def obtener_registros_para_exportacion(db: Session) -> List[Dict]:
    """Obtener todos los registros con clasificaciones para exportar"""
    registros = db.query(models.RegistroClinico).all()
    
    resultado = []
    for reg in registros:
        registro_dict = {
            'id': reg.id,
            'fecha_registro': reg.fecha_registro.isoformat() if reg.fecha_registro else None,
            'peso': reg.peso,
            'talla': reg.talla,
            'imc': reg.imc,
            'perimetro_abdominal': reg.perimetro_abdominal,
            'presion_arterial': f"{reg.presion_sistolica}/{reg.presion_diastolica}" if reg.presion_sistolica and reg.presion_diastolica else None,
            'presion_sistolica': reg.presion_sistolica,
            'presion_diastolica': reg.presion_diastolica,
            'pulso': reg.pulso,
            'glucosa': reg.glucosa,
            'momento_glucosa': reg.momento_glucosa,
            'hba1c': reg.hba1c,
            'colesterol_total': reg.colesterol_total,
            'ldl': reg.ldl,
            'hdl': reg.hdl,
            'trigliceridos': reg.trigliceridos,
            'datos_completos': 'Sí' if reg.datos_completos == 1 else 'No',
            'datos_inconsistentes': 'Sí' if reg.datos_inconsistentes == 1 else 'No',
        }
        
        # Agregar clasificación si existe
        if reg.clasificacion:
            registro_dict.update({
                'prioridad': reg.clasificacion.prioridad,
                'nivel_confianza': reg.clasificacion.nivel_confianza,
                'motivos': reg.clasificacion.motivos,
                'accion_sugerida': reg.clasificacion.accion_sugerida,
                'fecha_clasificacion': reg.clasificacion.fecha_clasificacion.isoformat() if reg.clasificacion.fecha_clasificacion else None,
            })
        else:
            registro_dict.update({
                'prioridad': None,
                'nivel_confianza': None,
                'motivos': None,
                'accion_sugerida': None,
                'fecha_clasificacion': None,
            })
        
        resultado.append(registro_dict)
    
    return resultado
