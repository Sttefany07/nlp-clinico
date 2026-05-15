"""
Configuración de Reglas Clínicas para Clasificación
IMPORTANTE: Este sistema NO emite diagnósticos médicos.
Solo realiza clasificación inicial para priorización.
"""

# Rangos de referencia clínicos
RANGOS_CLINICOS = {
    # IMC (kg/m²)
    "imc": {
        "bajo_peso": (0, 18.5),
        "normal": (18.5, 24.9),
        "sobrepeso": (25, 29.9),
        "obesidad_1": (30, 34.9),
        "obesidad_2": (35, 39.9),
        "obesidad_3": (40, 100),
    },
    
    # Perímetro abdominal (cm)
    "perimetro_abdominal": {
        "normal_hombre": (0, 94),
        "riesgo_hombre": (94, 102),
        "riesgo_alto_hombre": (102, 200),
        "normal_mujer": (0, 80),
        "riesgo_mujer": (80, 88),
        "riesgo_alto_mujer": (88, 200),
    },
    
    # Presión arterial (mmHg)
    "presion_arterial": {
        "hipotension": {"sistolica": (0, 90), "diastolica": (0, 60)},
        "normal": {"sistolica": (90, 120), "diastolica": (60, 80)},
        "prehipertension": {"sistolica": (120, 139), "diastolica": (80, 89)},
        "hipertension_1": {"sistolica": (140, 159), "diastolica": (90, 99)},
        "hipertension_2": {"sistolica": (160, 179), "diastolica": (100, 109)},
        "crisis_hipertensiva": {"sistolica": (180, 300), "diastolica": (110, 200)},
    },
    
    # Frecuencia cardíaca (ppm)
    "pulso": {
        "bradicardia": (0, 60),
        "normal": (60, 100),
        "taquicardia": (100, 120),
        "taquicardia_severa": (120, 300),
    },
    
    # Glucosa en ayunas (mg/dL)
    "glucosa_ayunas": {
        "hipoglucemia": (0, 70),
        "normal": (70, 100),
        "prediabetes": (100, 125),
        "diabetes": (126, 600),
    },
    
    # Glucosa postprandial (mg/dL)
    "glucosa_postprandial": {
        "normal": (0, 140),
        "prediabetes": (140, 199),
        "diabetes": (200, 600),
    },
    
    # Glucosa aleatoria (mg/dL)
    "glucosa_aleatoria": {
        "normal": (0, 140),
        "elevada": (140, 199),
        "muy_elevada": (200, 600),
    },
    
    # HbA1c (%)
    "hba1c": {
        "normal": (0, 5.7),
        "prediabetes": (5.7, 6.4),
        "diabetes": (6.5, 20),
        "descontrol_severo": (9, 20),
    },
    
    # Colesterol total (mg/dL)
    "colesterol_total": {
        "deseable": (0, 200),
        "limite_alto": (200, 239),
        "alto": (240, 600),
    },
}


def evaluar_imc(imc):
    """Evaluar IMC y retornar nivel de alerta y mensaje"""
    if imc is None:
        return None, None, None
    
    if imc < 18.5:
        return "media", "IMC bajo (desnutrición)", "bajo_peso"
    elif 18.5 <= imc < 25:
        return "baja", "IMC normal", "normal"
    elif 25 <= imc < 30:
        return "media", "Sobrepeso", "sobrepeso"
    elif 30 <= imc < 35:
        return "media", "Obesidad grado I", "obesidad_1"
    elif 35 <= imc < 40:
        return "alta", "Obesidad grado II", "obesidad_2"
    else:
        return "alta", "Obesidad grado III (mórbida)", "obesidad_3"


def evaluar_perimetro_abdominal(pabd):
    """Evaluar perímetro abdominal (asumiendo promedio de ambos sexos)"""
    if pabd is None:
        return None, None, None
    
    # Usando criterio promedio (más conservador)
    if pabd < 87:  # promedio entre 94 y 80
        return "baja", "Perímetro abdominal normal", "normal"
    elif 87 <= pabd < 95:  # promedio entre 102 y 88
        return "media", "Perímetro abdominal aumentado (riesgo)", "riesgo"
    else:
        return "alta", "Perímetro abdominal muy aumentado (alto riesgo cardiovascular)", "riesgo_alto"


def evaluar_presion_arterial(sistolica, diastolica):
    """Evaluar presión arterial"""
    if sistolica is None or diastolica is None:
        return None, None, None
    
    # Clasificación según el valor más alto
    if sistolica < 90 or diastolica < 60:
        return "alta", "Hipotensión", "hipotension"
    elif sistolica >= 180 or diastolica >= 110:
        return "alta", "Crisis hipertensiva", "crisis"
    elif sistolica >= 160 or diastolica >= 100:
        return "alta", "Hipertensión grado 2", "hipertension_2"
    elif sistolica >= 140 or diastolica >= 90:
        return "media", "Hipertensión grado 1", "hipertension_1"
    elif sistolica >= 120 or diastolica >= 80:
        return "media", "Prehipertensión", "prehipertension"
    else:
        return "baja", "Presión arterial normal", "normal"


def evaluar_pulso(pulso):
    """Evaluar frecuencia cardíaca"""
    if pulso is None:
        return None, None, None
    
    if pulso < 50:
        return "alta", "Bradicardia severa", "bradicardia_severa"
    elif pulso < 60:
        return "media", "Bradicardia", "bradicardia"
    elif 60 <= pulso <= 100:
        return "baja", "Frecuencia cardíaca normal", "normal"
    elif 100 < pulso <= 120:
        return "media", "Taquicardia leve", "taquicardia"
    else:
        return "alta", "Taquicardia severa", "taquicardia_severa"


def evaluar_glucosa(glucosa, momento):
    """Evaluar glucosa según momento de medición"""
    if glucosa is None:
        return None, None, None
    
    momento = (momento or "").upper()
    
    # Glucosa en ayunas
    if momento == "AYUNAS":
        if glucosa < 70:
            return "alta", "Hipoglucemia en ayunas", "hipoglucemia"
        elif glucosa < 100:
            return "baja", "Glucosa en ayunas normal", "normal"
        elif glucosa < 126:
            return "media", "Glucosa en ayunas elevada (prediabetes)", "prediabetes"
        else:
            return "alta", "Glucosa en ayunas muy elevada (rango diabético)", "diabetes"
    
    # Glucosa postprandial
    elif momento == "POST" or momento == "POSTPRANDIAL":
        if glucosa < 140:
            return "baja", "Glucosa postprandial normal", "normal"
        elif glucosa < 200:
            return "media", "Glucosa postprandial elevada (prediabetes)", "prediabetes"
        else:
            return "alta", "Glucosa postprandial muy elevada (rango diabético)", "diabetes"
    
    # Glucosa aleatoria
    else:
        if glucosa < 70:
            return "alta", "Hipoglucemia", "hipoglucemia"
        elif glucosa < 140:
            return "baja", "Glucosa aleatoria normal", "normal"
        elif glucosa < 200:
            return "media", "Glucosa aleatoria elevada", "elevada"
        else:
            return "alta", "Glucosa aleatoria muy elevada (rango diabético)", "muy_elevada"


def evaluar_hba1c(hba1c):
    """Evaluar hemoglobina glicosilada"""
    if hba1c is None:
        return None, None, None
    
    if hba1c < 5.7:
        return "baja", "HbA1c normal", "normal"
    elif hba1c < 6.5:
        return "media", "HbA1c elevada (prediabetes)", "prediabetes"
    elif hba1c < 9:
        return "alta", "HbA1c en rango diabético", "diabetes"
    else:
        return "alta", "HbA1c severamente elevada (descontrol metabólico severo)", "descontrol_severo"


def evaluar_colesterol(colesterol):
    """Evaluar colesterol total"""
    if colesterol is None:
        return None, None, None
    
    if colesterol < 200:
        return "baja", "Colesterol total deseable", "deseable"
    elif colesterol < 240:
        return "media", "Colesterol total en límite alto", "limite_alto"
    else:
        return "alta", "Colesterol total alto", "alto"


# Configuración de mensajes del sistema
MENSAJES_SISTEMA = {
    "disclaimer": "⚕️ Clasificación clínica inicial generada por el sistema. Requiere validación por personal de salud.",
    "no_diagnostico": "Este sistema NO emite diagnósticos médicos definitivos.",
    "uso_apoyo": "Herramienta de apoyo para clasificación inicial según prioridad clínica.",
}
