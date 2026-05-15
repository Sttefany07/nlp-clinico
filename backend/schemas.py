"""
Esquemas Pydantic para validación de datos
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime

class RegistroClinicoBase(BaseModel):
    """Esquema base para registro clínico"""
    peso: Optional[float] = Field(None, ge=20, le=200, description="Peso en kg")
    talla: Optional[float] = Field(None, ge=1.0, le=2.2, description="Talla en metros")
    imc: Optional[float] = Field(None, ge=10, le=60, description="Índice de masa corporal")
    perimetro_abdominal: Optional[float] = Field(None, ge=50, le=200, description="Perímetro abdominal en cm")
    presion_sistolica: Optional[int] = Field(None, ge=60, le=250, description="Presión sistólica en mmHg")
    presion_diastolica: Optional[int] = Field(None, ge=30, le=150, description="Presión diastólica en mmHg")
    pulso: Optional[int] = Field(None, ge=30, le=200, description="Pulso en ppm")
    glucosa: Optional[float] = Field(None, ge=40, le=600, description="Glucosa en mg/dL")
    momento_glucosa: Optional[str] = Field(None, description="Momento de medición de glucosa")
    hba1c: Optional[float] = Field(None, ge=3, le=20, description="HbA1c en %")
    colesterol_total: Optional[float] = Field(None, ge=50, le=500, description="Colesterol total en mg/dL")
    ldl: Optional[float] = None
    hdl: Optional[float] = None
    trigliceridos: Optional[float] = None

class RegistroClinicoCreate(RegistroClinicoBase):
    """Esquema para crear registro clínico"""
    pass

class RegistroClinicoResponse(RegistroClinicoBase):
    """Esquema de respuesta de registro clínico"""
    id: int
    fecha_registro: datetime
    datos_completos: int
    datos_inconsistentes: int

    class Config:
        from_attributes = True

class ClasificacionBase(BaseModel):
    """Esquema base para clasificación"""
    prioridad: str = Field(..., description="Nivel de prioridad: alta, media, baja")
    nivel_confianza: str = Field(..., description="Nivel de confianza: alto, medio, bajo")
    motivos: List[str] = Field(default_factory=list, description="Lista de motivos de clasificación")
    accion_sugerida: str = Field(..., description="Acción sugerida")

class ClasificacionResponse(ClasificacionBase):
    """Esquema de respuesta de clasificación"""
    id: int
    registro_id: int
    fecha_clasificacion: datetime
    version_algoritmo: str

    class Config:
        from_attributes = True

class RegistroConClasificacion(RegistroClinicoResponse):
    """Esquema de registro con su clasificación"""
    clasificacion: Optional[ClasificacionResponse] = None

class EstadisticasDashboard(BaseModel):
    """Esquema para estadísticas del dashboard"""
    total_registros: int
    prioridad_alta: int
    prioridad_media: int
    prioridad_baja: int
    porcentaje_datos_completos: float
    porcentaje_datos_inconsistentes: float
    promedio_imc: Optional[float] = None
    promedio_presion_sistolica: Optional[float] = None
    promedio_glucosa: Optional[float] = None

class UploadResponse(BaseModel):
    """Esquema de respuesta al cargar archivo"""
    mensaje: str
    registros_procesados: int
    registros_exitosos: int
    registros_fallidos: int
    errores: List[str] = Field(default_factory=list)

class ReglaClinicaBase(BaseModel):
    """Esquema base para regla clínica"""
    nombre: str
    descripcion: Optional[str] = None
    variable: str
    condicion: str
    valor_min: Optional[float] = None
    valor_max: Optional[float] = None
    nivel_alerta: str
    peso: int = 1
    activa: int = 1

class ReglaClinicaResponse(ReglaClinicaBase):
    """Esquema de respuesta de regla clínica"""
    id: int
    fecha_creacion: datetime

    class Config:
        from_attributes = True
