"""
Modelos de base de datos SQLAlchemy
"""
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class RegistroClinico(Base):
    """
    Tabla de registros clínicos de pacientes
    """
    __tablename__ = "registros_clinicos"

    id = Column(Integer, primary_key=True, index=True)
    
    # Datos del registro
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    # Datos antropométricos
    peso = Column(Float, nullable=True)
    talla = Column(Float, nullable=True)
    imc = Column(Float, nullable=True)
    perimetro_abdominal = Column(Float, nullable=True)
    
    # Signos vitales
    presion_sistolica = Column(Integer, nullable=True)
    presion_diastolica = Column(Integer, nullable=True)
    pulso = Column(Integer, nullable=True)
    
    # Datos metabólicos
    glucosa = Column(Float, nullable=True)
    momento_glucosa = Column(String(50), nullable=True)
    hba1c = Column(Float, nullable=True)
    colesterol_total = Column(Float, nullable=True)
    
    # Datos adicionales (opcional)
    ldl = Column(Float, nullable=True)
    hdl = Column(Float, nullable=True)
    trigliceridos = Column(Float, nullable=True)
    
    # Metadata
    datos_completos = Column(Integer, default=0)  # 1 = completo, 0 = incompleto
    datos_inconsistentes = Column(Integer, default=0)  # 1 = inconsistente, 0 = consistente
    
    # Relación con clasificación
    clasificacion = relationship("Clasificacion", back_populates="registro", uselist=False)


class Clasificacion(Base):
    """
    Tabla de clasificaciones generadas
    """
    __tablename__ = "clasificaciones"

    id = Column(Integer, primary_key=True, index=True)
    registro_id = Column(Integer, ForeignKey("registros_clinicos.id"), unique=True)
    
    # Resultado de clasificación
    prioridad = Column(String(20), nullable=False)  # alta, media, baja
    nivel_confianza = Column(String(20), nullable=False)  # alto, medio, bajo
    
    # Detalles de la clasificación
    motivos = Column(Text, nullable=True)  # JSON string con array de motivos
    accion_sugerida = Column(Text, nullable=True)
    
    # Metadata
    fecha_clasificacion = Column(DateTime, default=datetime.utcnow)
    version_algoritmo = Column(String(20), default="1.0")
    
    # Relación
    registro = relationship("RegistroClinico", back_populates="clasificacion")


class ReglaClinica(Base):
    """
    Tabla de reglas clínicas configurables
    """
    __tablename__ = "reglas_clinicas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False, unique=True)
    descripcion = Column(Text, nullable=True)
    
    # Parámetros de la regla
    variable = Column(String(50), nullable=False)
    condicion = Column(String(50), nullable=False)  # >, <, >=, <=, ==, between
    valor_min = Column(Float, nullable=True)
    valor_max = Column(Float, nullable=True)
    
    # Resultado
    nivel_alerta = Column(String(20), nullable=False)  # alta, media, baja
    peso = Column(Integer, default=1)  # peso de la regla en el score final
    
    activa = Column(Integer, default=1)  # 1 = activa, 0 = inactiva
    fecha_creacion = Column(DateTime, default=datetime.utcnow)


class AuditoriaRegistro(Base):
    """
    Tabla de auditoría para tracking de operaciones
    """
    __tablename__ = "auditoria_registros"

    id = Column(Integer, primary_key=True, index=True)
    registro_id = Column(Integer, ForeignKey("registros_clinicos.id"), nullable=True)
    
    accion = Column(String(50), nullable=False)  # crear, clasificar, exportar
    detalles = Column(Text, nullable=True)
    fecha = Column(DateTime, default=datetime.utcnow)
    resultado = Column(String(20), nullable=False)  # exitoso, fallido
