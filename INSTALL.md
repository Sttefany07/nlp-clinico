# 🚀 Guía Rápida de Instalación

## ⚡ Instalación Rápida (5 minutos)

### Prerrequisitos
- ✅ Python 3.8+ instalado ([Descargar](https://www.python.org/downloads/))
- ✅ Node.js 16+ instalado ([Descargar](https://nodejs.org/))

### Paso 1: Configurar Backend (2 minutos)

```bash
# Navegar al directorio backend
cd clinical_classification_system/backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 2: Configurar Frontend (2 minutos)

```bash
# Navegar al directorio frontend
cd ../frontend

# Instalar dependencias
npm install
```

### Paso 3: Ejecutar el Sistema (1 minuto)

#### Opción A: Ejecución Manual

**Terminal 1 - Backend:**
```bash
cd backend
# Activar venv si no está activado
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

#### Opción B: Script Automático

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

### Paso 4: Acceder al Sistema

1. **Frontend:** http://localhost:5173
2. **API Docs:** http://localhost:8000/docs
3. **Backend:** http://localhost:8000

---

## 🧪 Probar con tu Dataset

1. Abrir http://localhost:5173
2. Ir a pestaña "Cargar Datos"
3. Seleccionar `Reporte_HRL_ATENCIONES_2026-05-07.xlsx`
4. Click en "Cargar y Clasificar"
5. Ver resultados en Dashboard

---

## ❓ Problemas Comunes

### Python no reconocido
```bash
# Verificar instalación
python --version
# o
python3 --version
```

### npm no reconocido
```bash
# Verificar instalación
npm --version
node --version
```

### Puerto 8000 ocupado
```bash
# Cambiar puerto del backend
uvicorn main:app --port 8001

# Actualizar en frontend/src/services/api.js:
# const API_BASE_URL = 'http://localhost:8001';
```

### Error de CORS
- Verificar que backend esté en puerto 8000
- Verificar que frontend esté en puerto 5173
- Reiniciar ambos servicios

---

## 📊 Verificación de Instalación

### ✅ Backend funcionando correctamente
```bash
curl http://localhost:8000/health
# Respuesta esperada: {"status":"healthy"}
```

### ✅ Frontend funcionando correctamente
- Abrir http://localhost:5173
- Debe mostrar la interfaz del sistema

---

## 🎯 Próximos Pasos

1. ✅ Cargar el dataset de prueba
2. ✅ Explorar el Dashboard
3. ✅ Revisar registros clasificados
4. ✅ Exportar resultados
5. ✅ Consultar la documentación completa en README.md

---

## 📞 ¿Necesitas Ayuda?

1. Consulta el README.md completo
2. Revisa la documentación de la API en /docs
3. Verifica los logs del backend en la terminal
4. Abre la consola del navegador (F12) para errores del frontend
