# 🧪 GUÍA DE PRUEBAS Y VALIDACIÓN

## Checklist de Pruebas Completas del Sistema

---

## 1️⃣ PRUEBAS DE INSTALACIÓN

### ✅ Verificar Prerrequisitos

```bash
# Verificar Python
python --version
# Debe mostrar: Python 3.8.x o superior

# Verificar Node.js
node --version
# Debe mostrar: v16.x.x o superior

# Verificar npm
npm --version
# Debe mostrar: 8.x.x o superior
```

### ✅ Instalación del Backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate
# Activar (Linux/Mac)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Verificar instalación
python -c "import fastapi; import pandas; import sqlalchemy; print('✅ Todas las dependencias instaladas')"
```

**Resultado esperado:** ✅ Todas las dependencias instaladas

### ✅ Instalación del Frontend

```bash
cd frontend

# Instalar dependencias
npm install

# Verificar instalación
npm list react
# Debe mostrar: react@18.2.0
```

**Resultado esperado:** Sin errores de dependencias

---

## 2️⃣ PRUEBAS DE EJECUCIÓN

### ✅ Iniciar Backend

```bash
cd backend
python main.py
```

**Salida esperada:**
```
INFO:     Started server process
INFO:     Waiting for application startup.
✅ Base de datos inicializada
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### ✅ Verificar Health Check

```bash
# En otra terminal
curl http://localhost:8000/health
```

**Respuesta esperada:**
```json
{"status":"healthy"}
```

### ✅ Verificar Documentación API

Abrir en navegador: http://localhost:8000/docs

**Resultado esperado:** Página de Swagger UI con todos los endpoints

### ✅ Iniciar Frontend

```bash
cd frontend
npm run dev
```

**Salida esperada:**
```
VITE v5.0.11  ready in XXX ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

### ✅ Verificar Frontend

Abrir en navegador: http://localhost:5173

**Resultado esperado:** Interfaz del sistema cargada correctamente

---

## 3️⃣ PRUEBAS DE FUNCIONALIDAD - BACKEND

### Test 1: Endpoint Raíz

```bash
curl http://localhost:8000/
```

**Respuesta esperada:**
```json
{
  "mensaje": "Sistema de Clasificación Clínica Inicial - API v1.0",
  "documentacion": "/docs",
  "estado": "activo"
}
```

### Test 2: Obtener Estadísticas (BD vacía)

```bash
curl http://localhost:8000/api/estadisticas
```

**Respuesta esperada:**
```json
{
  "total_registros": 0,
  "prioridad_alta": 0,
  "prioridad_media": 0,
  "prioridad_baja": 0,
  "porcentaje_datos_completos": 0,
  "porcentaje_datos_inconsistentes": 0,
  "promedio_imc": null,
  "promedio_presion_sistolica": null,
  "promedio_glucosa": null
}
```

### Test 3: Upload de Dataset (vía API)

```bash
# Reemplazar RUTA_AL_ARCHIVO con la ruta real
curl -X POST "http://localhost:8000/api/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@RUTA_AL_ARCHIVO/Reporte_HRL_ATENCIONES_2026-05-07.xlsx"
```

**Respuesta esperada:**
```json
{
  "mensaje": "Procesamiento completado. 1057 registros clasificados exitosamente.",
  "registros_procesados": 1057,
  "registros_exitosos": 1057,
  "registros_fallidos": 0,
  "errores": []
}
```

### Test 4: Verificar Registros Clasificados

```bash
curl "http://localhost:8000/api/registros?limit=5"
```

**Respuesta esperada:** Array con 5 registros clasificados

### Test 5: Obtener Estadísticas (después de carga)

```bash
curl http://localhost:8000/api/estadisticas
```

**Verificar:**
- total_registros = 1057
- Suma de prioridades = 1057
- Promedios calculados (no null)

---

## 4️⃣ PRUEBAS DE FUNCIONALIDAD - FRONTEND

### Test 1: Indicador de Conexión

**Pasos:**
1. Abrir http://localhost:5173
2. Verificar esquina superior derecha

**Resultado esperado:** 
- 🟢 Punto verde
- Texto "Conectado"

### Test 2: Navegación entre Pestañas

**Pasos:**
1. Click en "Cargar Datos"
2. Click en "Dashboard"
3. Click en "Registros"

**Resultado esperado:** Las tres pestañas funcionan sin errores

### Test 3: Carga de Archivo

**Pasos:**
1. Ir a pestaña "Cargar Datos"
2. Click en "Seleccionar archivo"
3. Elegir `Reporte_HRL_ATENCIONES_2026-05-07.xlsx`
4. Verificar que aparezca el nombre del archivo
5. Click en "Cargar y Clasificar"
6. Esperar procesamiento

**Resultado esperado:**
- ✅ Mensaje de éxito
- Mostrar: "1057 registros clasificados exitosamente"
- Sin errores en la consola del navegador (F12)

### Test 4: Verificar Dashboard

**Pasos:**
1. Ir a pestaña "Dashboard"
2. Verificar todas las tarjetas

**Resultado esperado:**
- Total Registros: 1057
- Prioridad Alta: número > 0
- Prioridad Media: número > 0
- Prioridad Baja: número > 0
- Gráficos de barras visibles
- Promedios clínicos mostrados

### Test 5: Tabla de Registros

**Pasos:**
1. Ir a pestaña "Registros"
2. Verificar que se muestren registros

**Resultado esperado:**
- Tabla con múltiples filas
- Columnas visibles: ID, IMC, Presión, Glucosa, Prioridad, etc.
- Badges de colores según prioridad

### Test 6: Filtros

**Pasos:**
1. En pestaña "Registros"
2. Seleccionar filtro "🔴 Alta"
3. Seleccionar filtro "🟡 Media"
4. Seleccionar filtro "🟢 Baja"
5. Seleccionar "Todas las prioridades"

**Resultado esperado:**
- La tabla se filtra correctamente
- Contador de registros cambia

### Test 7: Búsqueda

**Pasos:**
1. En pestaña "Registros"
2. Escribir un ID en la búsqueda (ej: "1")
3. Limpiar búsqueda

**Resultado esperado:**
- Filtra registros que coinciden
- Vuelve a mostrar todos al limpiar

### Test 8: Ver Detalle de Registro

**Pasos:**
1. En pestaña "Registros"
2. Click en botón "Ver" de cualquier registro

**Resultado esperado:**
- Modal se abre
- Muestra todos los datos clínicos
- Muestra clasificación completa
- Muestra motivos en lista
- Botón "Cerrar" funciona

### Test 9: Exportar CSV

**Pasos:**
1. En pestaña "Registros"
2. Click en botón "CSV"

**Resultado esperado:**
- Archivo CSV se descarga
- Nombre: clasificacion_YYYY-MM-DD.csv
- Contiene 1057 registros + headers
- Abre correctamente en Excel

### Test 10: Exportar Excel

**Pasos:**
1. En pestaña "Registros"
2. Click en botón "Excel"

**Resultado esperado:**
- Archivo XLSX se descarga
- Nombre: clasificacion_YYYY-MM-DD.xlsx
- Contiene 1057 registros
- Abre correctamente en Excel

---

## 5️⃣ PRUEBAS DE CLASIFICACIÓN

### Test 1: Verificar Clasificación de Prioridad Alta

**Buscar registros con:**
- IMC > 40 (obesidad mórbida)
- O Presión > 180/110 (crisis hipertensiva)
- O HbA1c > 9% (descontrol severo)

**Verificar:**
- Prioridad = "alta"
- Badge rojo
- Motivos apropiados

### Test 2: Verificar Clasificación de Prioridad Media

**Buscar registros con:**
- IMC 25-35 (sobrepeso u obesidad I)
- Presión 140-159/90-99 (hipertensión I)
- Glucosa ayunas 100-125 (prediabetes)

**Verificar:**
- Prioridad = "media"
- Badge amarillo
- Motivos apropiados

### Test 3: Verificar Clasificación de Prioridad Baja

**Buscar registros con:**
- IMC 18.5-24.9 (normal)
- Presión < 120/80 (normal)
- Glucosa < 100 (normal)

**Verificar:**
- Prioridad = "baja"
- Badge verde
- Motivos apropiados

### Test 4: Verificar Nivel de Confianza

**Verificar:**
- Registros con todos los datos: confianza = "alto"
- Registros con ~70% datos: confianza = "medio"
- Registros con <50% datos: confianza = "bajo"

---

## 6️⃣ PRUEBAS DE LIMPIEZA DE DATOS

### Test 1: Conversión de Columnas

**Verificar en BD o exportación:**
- IMC: números decimales (no texto "-")
- Pulso: números enteros
- Glucosa: números decimales
- HbA1c: números decimales
- Col.Total: números decimales

### Test 2: Separación de Presión

**Verificar:**
- Columna original: "120/80"
- Columnas generadas:
  - presion_sistolica: 120
  - presion_diastolica: 80

### Test 3: Normalización de Momento

**Verificar:**
- "AYUNAS" → "AYUNAS"
- "POST" → "POST"
- "POSTPRANDIAL" → "POST"
- "ALEATORIA" → "ALEATORIA"

### Test 4: Cálculo de IMC

**Verificar:**
- IMC = peso / (talla²)
- Comparar con IMC reportado
- Diferencia < 1.0

---

## 7️⃣ PRUEBAS DE VALIDACIÓN

### Test 1: Archivo Inválido

**Pasos:**
1. Intentar cargar un archivo .txt o .pdf

**Resultado esperado:**
- Error: "Solo se aceptan archivos CSV o Excel"

### Test 2: Dataset Vacío

**Pasos:**
1. Crear un Excel vacío
2. Intentar cargarlo

**Resultado esperado:**
- Error apropiado
- Sin crash del sistema

### Test 3: Columnas Faltantes

**Pasos:**
1. Crear Excel sin columna "Peso"
2. Intentar cargarlo

**Resultado esperado:**
- Procesa lo que puede
- Marca datos como incompletos

---

## 8️⃣ PRUEBAS DE BASE DE DATOS

### Verificar Tablas Creadas

```bash
cd backend
python
```

```python
from database import engine
from sqlalchemy import inspect

inspector = inspect(engine)
tables = inspector.get_table_names()
print("Tablas creadas:", tables)
# Debe mostrar: ['registros_clinicos', 'clasificaciones', 'reglas_clinicas', 'auditoria_registros']
```

### Verificar Registros en BD

```python
from database import SessionLocal
from models import RegistroClinico, Clasificacion

db = SessionLocal()
total = db.query(RegistroClinico).count()
print(f"Total registros: {total}")
# Debe mostrar: Total registros: 1057

clasificados = db.query(Clasificacion).count()
print(f"Total clasificados: {clasificados}")
# Debe mostrar: Total clasificados: 1057
```

---

## 9️⃣ PRUEBAS DE RENDIMIENTO

### Test 1: Tiempo de Carga

**Medir:**
- Tiempo desde "Cargar y Clasificar" hasta "éxito"

**Aceptable:** < 10 segundos para 1,057 registros

### Test 2: Tiempo de Dashboard

**Medir:**
- Tiempo de carga del dashboard

**Aceptable:** < 2 segundos

### Test 3: Tiempo de Exportación

**Medir:**
- Tiempo desde click en "Excel" hasta descarga

**Aceptable:** < 3 segundos

---

## 🔟 PRUEBAS DE INTERFAZ

### Test 1: Responsive Design

**Pasos:**
1. Abrir DevTools (F12)
2. Toggle device toolbar
3. Probar en: iPhone, iPad, Desktop

**Verificar:**
- Todos los elementos visibles
- Sin scroll horizontal
- Botones accesibles

### Test 2: Disclaimers Médicos

**Verificar que aparezcan en:**
- ✅ Componente FileUpload
- ✅ Dashboard
- ✅ Footer de la aplicación

**Texto esperado:**
"⚕️ Este sistema NO emite diagnósticos médicos..."

---

## 📋 CHECKLIST FINAL

### Instalación
- [ ] Python 3.8+ instalado
- [ ] Node.js 16+ instalado
- [ ] Backend: venv creado
- [ ] Backend: dependencias instaladas
- [ ] Frontend: dependencias instaladas

### Ejecución
- [ ] Backend inicia sin errores
- [ ] Health check responde OK
- [ ] Frontend inicia sin errores
- [ ] Interfaz carga correctamente

### Funcionalidad
- [ ] Carga de dataset funciona
- [ ] Clasificación automática funciona
- [ ] Dashboard muestra estadísticas
- [ ] Tabla de registros funciona
- [ ] Filtros funcionan
- [ ] Búsqueda funciona
- [ ] Vista detalle funciona
- [ ] Exportación CSV funciona
- [ ] Exportación Excel funciona

### Validación
- [ ] Clasificación alta correcta
- [ ] Clasificación media correcta
- [ ] Clasificación baja correcta
- [ ] Nivel de confianza correcto
- [ ] Limpieza de datos correcta

### Calidad
- [ ] Sin errores en consola
- [ ] Sin warnings críticos
- [ ] Rendimiento aceptable
- [ ] Responsive en móviles
- [ ] Disclaimers visibles

---

## 🐛 REPORTE DE ERRORES

Si encuentras algún error, documenta:

1. **¿Qué estabas haciendo?**
2. **¿Qué esperabas que pasara?**
3. **¿Qué pasó en realidad?**
4. **Logs de la consola** (F12)
5. **Logs del backend** (terminal)

---

## ✅ CRITERIOS DE ACEPTACIÓN

El sistema está **LISTO PARA USO** si:

✅ Todas las instalaciones exitosas  
✅ Todos los componentes inician  
✅ Carga y clasifica 1,057 registros  
✅ Dashboard muestra datos correctos  
✅ Exportación funciona  
✅ Sin errores críticos  
✅ Disclaimers visibles  

---

## 📞 SIGUIENTE PASO

Una vez completadas todas las pruebas, el sistema está listo para:

1. **Demostración** a stakeholders
2. **Validación médica** de reglas de clasificación
3. **Análisis** de resultados clasificados
4. **Documentación** de hallazgos para investigación
5. **Presentación** académica

---

**¡Sistema validado y listo para uso! 🎉**
