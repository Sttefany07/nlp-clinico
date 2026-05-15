# 🎯 GUÍA PASO A PASO - INICIO RÁPIDO

## Tu Primera Sesión con el Sistema (10 minutos)

---

## 📥 PASO 1: DESCARGAR EL PROYECTO

Ya tienes la carpeta `clinical_classification_system` descargada.

**Contenido:**
```
clinical_classification_system/
├── backend/        ← Código del servidor
├── frontend/       ← Código de la interfaz
├── README.md       ← Documentación completa
├── INSTALL.md      ← Esta guía
└── start.bat/sh    ← Scripts de inicio
```

---

## ⚙️ PASO 2: INSTALAR DEPENDENCIAS (5 minutos)

### Windows:

**2.1. Abrir PowerShell o CMD en la carpeta del proyecto**

```bash
# Navegar a la carpeta backend
cd clinical_classification_system\backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
venv\Scripts\activate

# Deberías ver (venv) al inicio de la línea

# Instalar dependencias
pip install -r requirements.txt

# Esperar ~2 minutos mientras se instalan
```

**2.2. Abrir OTRA terminal para el frontend**

```bash
# Navegar a la carpeta frontend
cd clinical_classification_system\frontend

# Instalar dependencias
npm install

# Esperar ~3 minutos mientras se instalan
```

### Linux/Mac:

**2.1. Terminal 1 - Backend**

```bash
cd clinical_classification_system/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**2.2. Terminal 2 - Frontend**

```bash
cd clinical_classification_system/frontend
npm install
```

---

## ▶️ PASO 3: INICIAR EL SISTEMA (1 minuto)

### Opción A: Manual (Recomendado la primera vez)

**Terminal 1 - Backend:**
```bash
cd backend
# Si venv no está activado:
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

python main.py
```

**Verás:**
```
INFO:     Started server process
✅ Base de datos inicializada
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

**Verás:**
```
VITE v5.0.11  ready in XXX ms

➜  Local:   http://localhost:5173/
```

### Opción B: Script Automático

**Windows:**
```bash
# Doble click en start.bat
# O desde cmd:
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

---

## 🌐 PASO 4: ABRIR EL SISTEMA (30 segundos)

1. **Abrir navegador** (Chrome, Firefox, Edge)

2. **Ir a:** http://localhost:5173

3. **Verás:**
   ```
   ┌─────────────────────────────────────┐
   │  Sistema de Clasificación Clínica   │
   │                                     │
   │  [Cargar Datos] [Dashboard] [Registros] │
   │                                     │
   │  Estado: 🟢 Conectado               │
   └─────────────────────────────────────┘
   ```

**Si ves 🟢 Conectado = ¡TODO FUNCIONA!**

---

## 📤 PASO 5: CARGAR TU DATASET (2 minutos)

### 5.1. Ubicar tu archivo

Asegúrate de tener:
- `Reporte_HRL_ATENCIONES_2026-05-07.xlsx`

### 5.2. En el navegador

1. **Click en "Cargar Datos"**

2. **Verás una zona con:**
   ```
   ┌─────────────────────────────────┐
   │     📊                          │
   │  Seleccionar archivo            │
   │  o arrastrar aquí               │
   │                                 │
   │  Formatos: CSV, Excel           │
   └─────────────────────────────────┘
   ```

3. **Click en "Seleccionar archivo"**

4. **Elegir:** `Reporte_HRL_ATENCIONES_2026-05-07.xlsx`

5. **Verás:**
   ```
   ✅ Reporte_HRL_ATENCIONES_2026-05-07.xlsx
      186.7 KB
      [Quitar]
   ```

6. **Click en el botón azul:** `[Cargar y Clasificar]`

7. **Esperar 3-5 segundos...**

8. **Verás:**
   ```
   ✅ ¡Carga exitosa!
   Procesamiento completado. 1057 registros clasificados.
   
   Procesados: 1057
   Exitosos:   1057
   Fallidos:   0
   ```

**¡PERFECTO! Tus datos están clasificados.**

---

## 📊 PASO 6: VER EL DASHBOARD (1 minuto)

1. **Click en pestaña "Dashboard"**

2. **Verás 4 tarjetas grandes:**
   ```
   ┌──────────────┬──────────────┬──────────────┬──────────────┐
   │ Total        │ Prioridad    │ Prioridad    │ Prioridad    │
   │ Registros    │ Alta         │ Media        │ Baja         │
   │              │              │              │              │
   │   1057       │    XXX       │    XXX       │    XXX       │
   └──────────────┴──────────────┴──────────────┴──────────────┘
   ```

3. **Debajo verás:**
   - Gráfico de calidad de datos
   - Promedios clínicos (IMC, Presión, Glucosa)
   - Gráfico de barras de distribución

**Esto te da una visión general de tu población.**

---

## 📋 PASO 7: VER REGISTROS CLASIFICADOS (2 minutos)

1. **Click en pestaña "Registros"**

2. **Verás una tabla con:**
   ```
   ID  │ IMC   │ Presión  │ Glucosa │ Prioridad    │ Ver
   ────┼───────┼──────────┼─────────┼──────────────┼────
   1   │ 24.5  │ 120/80   │ 95      │ 🟢 Baja      │ 👁️
   2   │ 35.2  │ 160/95   │ 180     │ 🔴 Alta      │ 👁️
   3   │ 28.1  │ 135/85   │ 110     │ 🟡 Media     │ 👁️
   ```

3. **Puedes:**
   - 🔍 Buscar por ID
   - 🔽 Filtrar por prioridad (Alta/Media/Baja)
   - 👁️ Ver detalle completo de cada paciente

4. **Prueba filtrar:**
   - Click en selector → "🔴 Alta"
   - Solo verás pacientes de prioridad alta

---

## 👁️ PASO 8: VER DETALLE DE UN PACIENTE (1 minuto)

1. **En la tabla, click en "Ver" de cualquier registro**

2. **Se abrirá un modal con:**
   ```
   ╔══════════════════════════════════════╗
   ║  Detalle del Registro #1             ║
   ╠══════════════════════════════════════╣
   ║                                      ║
   ║  DATOS CLÍNICOS                      ║
   ║  Peso:        75.0 kg                ║
   ║  Talla:       1.75 m                 ║
   ║  IMC:         24.5                   ║
   ║  P.Abd:       85 cm                  ║
   ║  Presión:     120/80 mmHg            ║
   ║  Pulso:       72 ppm                 ║
   ║  Glucosa:     95 mg/dL (AYUNAS)      ║
   ║  HbA1c:       5.5%                   ║
   ║                                      ║
   ║  CLASIFICACIÓN                       ║
   ║  Prioridad:   🟢 BAJA                ║
   ║  Confianza:   alto                   ║
   ║                                      ║
   ║  Motivos:                            ║
   ║  • IMC normal                        ║
   ║  • Presión arterial normal           ║
   ║  • Glucosa en ayunas normal          ║
   ║                                      ║
   ║  Acción Sugerida:                    ║
   ║  Consulta médica de rutina.          ║
   ║  Continuar monitoreo regular.        ║
   ║                                      ║
   ║          [Cerrar]                    ║
   ╚══════════════════════════════════════╝
   ```

**Aquí ves el análisis completo del paciente.**

---

## 💾 PASO 9: EXPORTAR RESULTADOS (30 segundos)

1. **En la pestaña "Registros"**

2. **Arriba a la derecha verás dos botones:**
   ```
   [CSV]  [Excel]
   ```

3. **Click en "Excel"**

4. **Se descargará automáticamente:**
   ```
   clasificacion_2026-05-09.xlsx
   ```

5. **Abrir el archivo en Excel**

6. **Verás todas las columnas:**
   - Datos clínicos (Peso, Talla, IMC, etc.)
   - Prioridad asignada
   - Nivel de confianza
   - Motivos de clasificación
   - Acción sugerida

**¡Listo! Tienes tus resultados exportados.**

---

## ✅ VERIFICACIÓN FINAL

### Checklist de Primera Sesión:

- [ ] Backend iniciado sin errores
- [ ] Frontend abierto en http://localhost:5173
- [ ] Estado muestra 🟢 Conectado
- [ ] Archivo cargado exitosamente
- [ ] Dashboard muestra datos
- [ ] Tabla de registros visible
- [ ] Detalle de paciente se abre correctamente
- [ ] Exportación funciona

**Si todos tienen ✅ = ¡SISTEMA FUNCIONANDO PERFECTAMENTE!**

---

## 🎯 RESUMEN DE LO QUE ACABAS DE HACER

1. ✅ Instalaste el sistema completo
2. ✅ Iniciaste backend y frontend
3. ✅ Cargaste 1,057 registros reales
4. ✅ Clasificaste automáticamente a todos los pacientes
5. ✅ Viste estadísticas en el dashboard
6. ✅ Exploraste registros individuales
7. ✅ Exportaste los resultados

**Tiempo total:** ~10 minutos

---

## 🚀 ¿QUÉ SIGUE?

### Ahora puedes:

1. **Analizar los resultados**
   - Revisar distribución de prioridades
   - Identificar patrones
   - Comparar con clasificación manual

2. **Validar con médicos**
   - Mostrar casos de prioridad alta
   - Verificar concordancia
   - Ajustar reglas si es necesario

3. **Preparar tu investigación**
   - Documentar hallazgos
   - Preparar gráficos
   - Redactar informe

4. **Explorar funcionalidades**
   - Probar diferentes filtros
   - Analizar casos específicos
   - Generar más exportaciones

---

## 🆘 SI ALGO NO FUNCIONA

### Backend no inicia:
```bash
# Verificar que venv esté activado
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Reinstalar dependencias
pip install -r requirements.txt
```

### Frontend muestra "Desconectado":
1. Verificar que backend esté corriendo
2. Abrir http://localhost:8000/health en navegador
3. Debe mostrar: `{"status":"healthy"}`

### Error al cargar archivo:
1. Verificar que sea .xlsx o .csv
2. Ver logs del backend en la terminal
3. Verificar que el archivo no esté corrupto

---

## 📚 MÁS INFORMACIÓN

- **Documentación completa:** `README.md`
- **Preguntas frecuentes:** `FAQ.md`
- **Guía de pruebas:** `PRUEBAS.md`
- **API Docs:** http://localhost:8000/docs

---

## 🎉 ¡FELICITACIONES!

Has completado exitosamente tu primera sesión con el Sistema de Clasificación Clínica.

El sistema está procesando datos reales de 1,057 pacientes y generando clasificaciones automáticas basadas en criterios clínicos.

**Próximo paso:** Explorar los resultados y comenzar tu análisis.

---

**Recuerda:** Este sistema es una herramienta de apoyo. Siempre requiere validación por personal de salud calificado.

**¿Dudas?** Consulta FAQ.md o README.md para más información.
