# Sistema de Clasificación Clínica Inicial

**Desarrollo de un sistema automatizado de clasificación clínica inicial para la priorización de pacientes en consulta externa en un hospital del norte peruano, 2026**

## 📋 Descripción

Sistema web tipo MVP que automatiza la clasificación inicial de pacientes en consulta externa utilizando variables antropométricas, signos vitales y datos metabólicos. El sistema clasifica a los pacientes en tres niveles de prioridad (alta, media, baja) mediante un algoritmo basado en reglas clínicas configurables.

### ⚠️ IMPORTANTE

- ✅ Este sistema **NO emite diagnósticos médicos definitivos**
- ✅ Es una **herramienta de apoyo** para clasificación inicial
- ✅ **Requiere validación por personal de salud**
- ✅ No reemplaza al personal médico

## 🎯 Características

- ✅ Carga masiva de datos (CSV/Excel)
- ✅ Clasificación automática basada en reglas clínicas
- ✅ Dashboard con estadísticas en tiempo real
- ✅ Visualización de registros clasificados
- ✅ Exportación de resultados (CSV/Excel)
- ✅ Sistema de auditoría
- ✅ Interfaz responsive y amigable

## 🏗️ Arquitectura

```
clinical_classification_system/
├── backend/                    # FastAPI Backend
│   ├── main.py                # API principal
│   ├── database.py            # Configuración BD
│   ├── models.py              # Modelos SQLAlchemy
│   ├── schemas.py             # Esquemas Pydantic
│   ├── crud.py                # Operaciones CRUD
│   ├── data_cleaning.py       # Limpieza de datos
│   ├── classification_engine.py  # Motor de clasificación
│   ├── rules_config.py        # Reglas clínicas
│   └── requirements.txt       # Dependencias Python
│
└── frontend/                   # React Frontend
    ├── src/
    │   ├── components/        # Componentes React
    │   │   ├── FileUpload.jsx
    │   │   ├── Dashboard.jsx
    │   │   └── RecordsTable.jsx
    │   ├── services/          # Servicios API
    │   │   └── api.js
    │   ├── utils/             # Utilidades
    │   │   └── validators.js
    │   ├── App.jsx            # Componente principal
    │   ├── main.jsx           # Entry point
    │   └── index.css          # Estilos globales
    ├── package.json
    └── vite.config.js
```

## 📊 Variables del Dataset Analizado

El sistema trabaja con las siguientes variables clínicas:

| Variable | Tipo | Descripción |
|----------|------|-------------|
| **Peso** | Float | Peso en kilogramos |
| **Talla** | Float | Talla en metros |
| **IMC** | Float | Índice de masa corporal (calculado) |
| **P.Abd** | Float | Perímetro abdominal en cm |
| **Presión** | String | Presión arterial "120/80" |
| **Pulso** | Integer | Frecuencia cardíaca en ppm |
| **Glucosa** | Float | Glucosa en mg/dL |
| **Momento** | String | Momento de medición (AYUNAS/POST/ALEATORIA) |
| **HbA1c** | Float | Hemoglobina glicosilada en % |
| **Col.Total** | Float | Colesterol total en mg/dL |

### Análisis del Dataset Recibido

- **Total de registros:** 1,057 pacientes
- **Datos completos:** 97.9% de registros con IMC
- **Presión arterial:** 100% de registros
- **Glucosa:** 96.9% de registros

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.8 o superior
- Node.js 16 o superior
- npm o yarn

### Paso 1: Clonar el repositorio

```bash
cd clinical_classification_system
```

### Paso 2: Configurar el Backend

```bash
# Ir al directorio backend
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 3: Configurar el Frontend

```bash
# Ir al directorio frontend
cd ../frontend

# Instalar dependencias
npm install
```

## ▶️ Ejecución del Sistema

### 1. Iniciar el Backend

```bash
cd backend

# Activar entorno virtual (si no está activado)
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Ejecutar servidor
python main.py

# O con uvicorn:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El backend estará disponible en: **http://localhost:8000**
Documentación API: **http://localhost:8000/docs**

### 2. Iniciar el Frontend

En otra terminal:

```bash
cd frontend

# Ejecutar en modo desarrollo
npm run dev
```

El frontend estará disponible en: **http://localhost:5173**

## 📖 Cómo Usar el Sistema

### Paso 1: Cargar el Dataset

1. Acceder a **http://localhost:5173**
2. Ir a la pestaña **"Cargar Datos"**
3. Seleccionar el archivo `Reporte_HRL_ATENCIONES_2026-05-07.xlsx`
4. Hacer clic en **"Cargar y Clasificar"**
5. Esperar a que el sistema procese los registros

### Paso 2: Ver Dashboard

1. Ir a la pestaña **"Dashboard"**
2. Visualizar estadísticas:
   - Total de registros procesados
   - Distribución por prioridad (Alta/Media/Baja)
   - Calidad de datos
   - Promedios clínicos

### Paso 3: Consultar Registros

1. Ir a la pestaña **"Registros"**
2. Filtrar por prioridad (opcional)
3. Buscar registros específicos
4. Ver detalle de cada clasificación

### Paso 4: Exportar Resultados

1. En la pestaña **"Registros"**
2. Hacer clic en **"CSV"** o **"Excel"**
3. El archivo se descargará automáticamente

## 🔬 Algoritmo de Clasificación

### Reglas Clínicas Implementadas

El sistema evalúa las siguientes variables:

#### 1. IMC (Índice de Masa Corporal)
- **Bajo peso** (< 18.5): Prioridad Media
- **Normal** (18.5-24.9): Prioridad Baja
- **Sobrepeso** (25-29.9): Prioridad Media
- **Obesidad I** (30-34.9): Prioridad Media
- **Obesidad II** (35-39.9): Prioridad Alta
- **Obesidad III** (≥40): Prioridad Alta

#### 2. Perímetro Abdominal
- **Normal** (< 87 cm promedio): Prioridad Baja
- **Riesgo** (87-95 cm): Prioridad Media
- **Alto riesgo** (> 95 cm): Prioridad Alta

#### 3. Presión Arterial
- **Hipotensión** (< 90/60): Prioridad Alta
- **Normal** (90-120 / 60-80): Prioridad Baja
- **Prehipertensión** (120-139 / 80-89): Prioridad Media
- **Hipertensión I** (140-159 / 90-99): Prioridad Media
- **Hipertensión II** (160-179 / 100-109): Prioridad Alta
- **Crisis hipertensiva** (≥ 180/110): Prioridad Alta

#### 4. Glucosa (según momento)
- **Ayunas:**
  - Hipoglucemia (< 70): Prioridad Alta
  - Normal (70-100): Prioridad Baja
  - Prediabetes (100-125): Prioridad Media
  - Diabetes (≥ 126): Prioridad Alta

- **Postprandial:**
  - Normal (< 140): Prioridad Baja
  - Prediabetes (140-199): Prioridad Media
  - Diabetes (≥ 200): Prioridad Alta

#### 5. HbA1c
- **Normal** (< 5.7%): Prioridad Baja
- **Prediabetes** (5.7-6.4%): Prioridad Media
- **Diabetes** (6.5-9%): Prioridad Alta
- **Descontrol severo** (> 9%): Prioridad Alta

#### 6. Colesterol Total
- **Deseable** (< 200 mg/dL): Prioridad Baja
- **Límite alto** (200-239): Prioridad Media
- **Alto** (≥ 240): Prioridad Alta

### Lógica de Clasificación Final

```
SI (alertas_altas >= 1) ENTONCES
    Prioridad = ALTA
SI NO, SI (alertas_medias >= 1) ENTONCES
    Prioridad = MEDIA
SI NO
    Prioridad = BAJA
```

### Nivel de Confianza

- **Alto:** ≥ 80% de datos disponibles
- **Medio:** 50-79% de datos disponibles
- **Bajo:** < 50% de datos disponibles

## 🗃️ Base de Datos

El sistema utiliza SQLite con las siguientes tablas:

### 1. registros_clinicos
Almacena los datos clínicos de cada paciente.

### 2. clasificaciones
Almacena el resultado de la clasificación de cada registro.

### 3. reglas_clinicas
Almacena las reglas clínicas configurables (futuro).

### 4. auditoria_registros
Registra todas las operaciones realizadas en el sistema.

## 📡 API Endpoints

### Principales Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información del sistema |
| GET | `/health` | Health check |
| POST | `/api/upload` | Cargar dataset |
| GET | `/api/registros` | Listar registros |
| GET | `/api/registros/{id}` | Detalle de registro |
| GET | `/api/estadisticas` | Estadísticas dashboard |
| POST | `/api/clasificar` | Clasificar registro manual |
| GET | `/api/exportar/csv` | Exportar a CSV |
| GET | `/api/exportar/excel` | Exportar a Excel |
| GET | `/api/reglas` | Listar reglas clínicas |

Documentación completa: **http://localhost:8000/docs**

## 🧪 Probar con el Dataset Real

### Opción 1: Interfaz Web (Recomendado)

1. Iniciar backend y frontend
2. Ir a **http://localhost:5173**
3. Cargar el archivo `Reporte_HRL_ATENCIONES_2026-05-07.xlsx`
4. Ver resultados en Dashboard y Registros

### Opción 2: API Directa

```bash
# Usando curl
curl -X POST "http://localhost:8000/api/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@Reporte_HRL_ATENCIONES_2026-05-07.xlsx"

# Ver estadísticas
curl http://localhost:8000/api/estadisticas

# Ver registros
curl http://localhost:8000/api/registros?limit=10
```

## 📥 Exportación de Resultados

### Formato CSV
El CSV exportado incluye:
- Todos los datos clínicos
- Prioridad asignada
- Nivel de confianza
- Motivos de clasificación
- Acción sugerida

### Formato Excel
El Excel incluye las mismas columnas en formato tabular listo para análisis.

## 🔧 Configuración Avanzada

### Modificar Reglas Clínicas

Editar el archivo `backend/rules_config.py`:

```python
# Ejemplo: Modificar rango de IMC
"imc": {
    "bajo_peso": (0, 18.5),
    "normal": (18.5, 24.9),
    # ... agregar más rangos
}
```

### Cambiar Puerto del Backend

```bash
uvicorn main:app --host 0.0.0.0 --port 9000
```

Actualizar en `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = 'http://localhost:9000';
```

## 📊 Estructura de Datos de Salida

### Ejemplo de Clasificación

```json
{
  "prioridad": "alta",
  "nivel_confianza": "alto",
  "motivos": [
    "Obesidad grado II",
    "Hipertensión grado 2",
    "HbA1c en rango diabético"
  ],
  "accion_sugerida": "Atención prioritaria. Evaluación médica urgente recomendada. Atención especial a: IMC, Presión Arterial, HbA1c.",
  "version_algoritmo": "1.0",
  "disclaimer": "⚕️ Clasificación clínica inicial generada por el sistema. Requiere validación por personal de salud."
}
```

## 🛡️ Privacidad y Seguridad

- ✅ No se almacena DNI ni datos personales identificables
- ✅ Solo se guardan datos clínicos necesarios
- ✅ Sistema de auditoría para tracking de operaciones
- ✅ No se emiten diagnósticos médicos
- ✅ Base de datos local (SQLite)

## 🐛 Solución de Problemas

### Error: "CORS policy"
- Verificar que el backend esté corriendo en puerto 8000
- Verificar configuración CORS en `backend/main.py`

### Error: "Connection refused"
- Verificar que el backend esté iniciado
- Verificar que el puerto 8000 esté libre

### Error al cargar archivo
- Verificar formato del archivo (CSV o Excel)
- Verificar que las columnas requeridas existan
- Ver logs del backend para detalles

### Base de datos bloqueada
```bash
# Eliminar base de datos y reiniciar
cd backend
rm clinical_classification.db
python main.py
```

## 📚 Tecnologías Utilizadas

### Backend
- **Python 3.8+**
- **FastAPI** - Framework web moderno
- **SQLAlchemy** - ORM
- **Pydantic** - Validación de datos
- **Pandas** - Procesamiento de datos
- **Uvicorn** - Servidor ASGI

### Frontend
- **React 18** - Framework UI
- **Vite** - Build tool
- **Tailwind CSS** - Estilos
- **Axios** - Cliente HTTP
- **Lucide React** - Iconos

## 🎓 Contexto Académico

Este proyecto es parte de:
**"Desarrollo de un sistema automatizado de clasificación clínica inicial para la priorización de pacientes en consulta externa en un hospital del norte peruano, 2026"**

### Objetivos Cumplidos

✅ Sistema web funcional tipo MVP  
✅ Clasificación basada en reglas clínicas  
✅ Procesamiento de 1,057 registros reales  
✅ Dashboard de visualización  
✅ Exportación de resultados  
✅ Documentación completa  

## 📞 Soporte

Para dudas o problemas:
1. Revisar esta documentación
2. Consultar `/docs` en la API
3. Verificar logs del backend
4. Revisar consola del navegador

## 📄 Licencia

Este es un proyecto académico de investigación para uso educativo.

---

**Desarrollado como sistema de apoyo para clasificación clínica inicial - No reemplaza el criterio médico profesional**
