# ❓ PREGUNTAS FRECUENTES (FAQ)

## 📋 GENERAL

### ¿Qué es este sistema?

Es un sistema web automatizado que clasifica a pacientes de consulta externa en tres niveles de prioridad (alta, media, baja) basándose en variables clínicas como IMC, presión arterial, glucosa, etc.

**IMPORTANTE:** Este sistema NO emite diagnósticos médicos. Es una herramienta de apoyo que requiere validación por personal de salud.

### ¿Para qué sirve?

Ayuda a priorizar pacientes en consulta externa identificando automáticamente a quienes requieren atención más urgente basándose en sus datos clínicos iniciales.

### ¿Reemplaza al médico?

**NO.** Este sistema es una herramienta de apoyo para clasificación inicial. Siempre requiere validación y supervisión de personal de salud calificado.

---

## 🔧 INSTALACIÓN Y CONFIGURACIÓN

### ¿Qué necesito para instalar el sistema?

- Python 3.8 o superior
- Node.js 16 o superior
- npm (viene con Node.js)
- 500 MB de espacio en disco
- Conexión a internet (solo para instalación)

### ¿Cuánto tiempo toma la instalación?

Aproximadamente 5-10 minutos siguiendo la guía de instalación rápida (INSTALL.md).

### ¿Funciona en Windows, Mac y Linux?

Sí, el sistema es multiplataforma y funciona en los tres sistemas operativos.

### ¿Necesito internet para usar el sistema?

Solo para la instalación inicial. Una vez instalado, funciona completamente offline.

### Error: "Python no reconocido"

Asegúrate de que Python esté instalado y agregado al PATH del sistema.

```bash
# Verificar instalación
python --version
# o
python3 --version
```

### Error: "npm no reconocido"

Asegúrate de que Node.js esté instalado correctamente.

```bash
# Verificar instalación
node --version
npm --version
```

---

## 📊 USO DEL SISTEMA

### ¿Qué formato de archivo acepta?

El sistema acepta archivos:
- Excel (.xlsx, .xls)
- CSV (.csv)

### ¿Cuántos registros puede procesar?

El sistema ha sido probado con 1,057 registros. Puede procesar hasta 10,000 registros en una sola carga.

### ¿Cuánto tarda en clasificar 1,000 pacientes?

Aproximadamente 2-5 segundos dependiendo de la potencia de tu computadora.

### ¿Qué columnas debe tener mi archivo?

Las columnas principales son:
- Peso
- Talla
- IMC (se calcula automáticamente si no existe)
- P.Abd (perímetro abdominal)
- Presión (formato "120/80")
- Pulso
- Glucosa
- Momento (AYUNAS, POST, ALEATORIA)
- HbA1c
- Col.Total (colesterol total)

**Nota:** El sistema funciona aunque falten algunas columnas, pero la confianza de la clasificación será menor.

### ¿Qué pasa si faltan datos en algunos registros?

El sistema clasificará con los datos disponibles y marcará el nivel de confianza como "bajo" o "medio" dependiendo de cuántos datos falten.

### ¿Puedo modificar las reglas de clasificación?

Sí, las reglas están en el archivo `backend/rules_config.py` y son completamente configurables.

### ¿Cómo exporto los resultados?

En la pestaña "Registros", usa los botones "CSV" o "Excel" para exportar todos los registros clasificados.

---

## 🏥 CLASIFICACIÓN CLÍNICA

### ¿Cómo funciona la clasificación?

El sistema evalúa 7 variables clínicas:
1. IMC
2. Perímetro abdominal
3. Presión arterial
4. Pulso
5. Glucosa (según momento)
6. HbA1c
7. Colesterol total

Cada variable genera alertas (alta, media, baja) y la prioridad final se determina por la alerta más crítica.

### ¿Qué significa "Prioridad Alta"?

Indica que el paciente tiene al menos un valor clínico significativamente alterado que requiere atención prioritaria. Ejemplos:
- IMC > 40 (obesidad mórbida)
- Presión > 180/110 (crisis hipertensiva)
- HbA1c > 9% (descontrol metabólico severo)

### ¿Qué significa "Prioridad Media"?

Indica que el paciente tiene valores moderadamente alterados o múltiples factores de riesgo. Ejemplos:
- IMC 25-35 (sobrepeso u obesidad)
- Presión 140-159/90-99 (hipertensión grado 1)
- Glucosa en ayunas 100-125 (prediabetes)

### ¿Qué significa "Prioridad Baja"?

Indica que los valores clínicos están dentro de rangos normales. No significa que el paciente no necesite atención, sino que no hay alertas en los parámetros evaluados.

### ¿Qué es el "Nivel de Confianza"?

Indica qué tan completos están los datos del paciente:
- **Alto:** ≥80% de datos disponibles
- **Medio:** 50-79% de datos disponibles
- **Bajo:** <50% de datos disponibles

Un nivel de confianza bajo sugiere que la clasificación podría cambiar si se obtienen más datos.

### ¿Por qué un paciente con diabetes está en "Prioridad Baja"?

El sistema clasifica basándose en los valores actuales, no en diagnósticos previos. Un paciente con diabetes bien controlada (glucosa normal, HbA1c <7%) puede tener prioridad baja. Esto NO significa que no necesite seguimiento médico regular.

---

## 💾 BASE DE DATOS

### ¿Dónde se guardan los datos?

En un archivo SQLite llamado `clinical_classification.db` en la carpeta `backend/`.

### ¿Puedo ver la base de datos?

Sí, puedes usar herramientas como:
- DB Browser for SQLite (https://sqlitebrowser.org/)
- DBeaver
- O cualquier cliente SQLite

### ¿Cómo borro todos los datos?

1. Detener el backend
2. Eliminar el archivo `backend/clinical_classification.db`
3. Reiniciar el backend (se creará una nueva BD vacía)

### ¿Se guardan datos personales?

No. El sistema NO almacena:
- DNI
- Nombres
- Direcciones
- Información personal identificable

Solo guarda datos clínicos necesarios para la clasificación.

---

## 🔒 SEGURIDAD Y PRIVACIDAD

### ¿Es seguro usar este sistema?

El sistema funciona completamente local en tu computadora. Los datos no se envían a internet ni a servidores externos.

### ¿Cumple con HIPAA o normas de privacidad?

El sistema está diseñado para NO almacenar datos personales identificables. Sin embargo, es responsabilidad del usuario:
- No incluir columnas con datos personales en el archivo de entrada
- Gestionar apropiadamente los archivos exportados
- Cumplir con las regulaciones locales de protección de datos

### ¿Puedo usar este sistema en producción?

Esta es una versión prototipo/MVP. Para uso en producción real se recomienda:
- Auditoría de seguridad completa
- Migración a base de datos empresarial (PostgreSQL)
- Implementación de autenticación y autorización
- Validación exhaustiva por personal médico
- Cumplimiento de normativas locales de salud

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### El backend no inicia

**Verificar:**
1. ¿Está el entorno virtual activado?
2. ¿Están todas las dependencias instaladas?
3. ¿Está el puerto 8000 libre?

```bash
# Verificar puerto
netstat -ano | findstr :8000  # Windows
lsof -i :8000                  # Linux/Mac
```

### El frontend muestra "Desconectado"

**Verificar:**
1. ¿Está el backend corriendo?
2. Probar: http://localhost:8000/health en el navegador
3. Revisar consola del navegador (F12) para errores de CORS

### Error: "CORS policy"

El frontend y backend deben estar en los puertos correctos:
- Backend: 8000
- Frontend: 5173

Si cambiaste los puertos, actualiza `frontend/src/services/api.js`

### Error al cargar archivo

**Verificar:**
1. ¿Es un archivo .xlsx, .xls o .csv?
2. ¿Tiene encabezados en la primera fila?
3. ¿El archivo no está corrupto?
4. Revisar logs del backend para detalles específicos

### El Dashboard muestra "0" en todo

Esto significa que no hay datos cargados. Ir a "Cargar Datos" y subir un archivo primero.

### Exportación no funciona

**Verificar:**
1. ¿Hay registros en la base de datos?
2. ¿El navegador está bloqueando descargas?
3. Revisar consola del navegador (F12)

---

## 📈 RENDIMIENTO

### ¿Cuánta RAM necesita?

Mínimo 2 GB de RAM, recomendado 4 GB o más.

### ¿Cuánto espacio en disco?

- Instalación: ~500 MB
- Por cada 1,000 registros: ~5 MB

### El sistema va lento

**Optimizaciones:**
1. Cargar archivos en lotes más pequeños (<5,000 registros)
2. Cerrar otras aplicaciones
3. Actualizar a computadora con más RAM

---

## 🎓 ACADÉMICO Y RESEARCH

### ¿Puedo usar esto para mi investigación?

Sí, es un proyecto académico de código abierto. Recuerda citar apropiadamente.

### ¿Cómo cito este sistema?

```
Sistema de Clasificación Clínica Inicial para la Priorización de Pacientes 
en Consulta Externa. Versión 1.0. Hospital del Norte Peruano, 2026.
```

### ¿Puedo modificar el código?

Sí, el código es completamente modificable. Las reglas clínicas están en `backend/rules_config.py`.

### ¿Dónde puedo reportar bugs o sugerir mejoras?

Documenta el bug con:
- Qué estabas haciendo
- Qué esperabas que pasara
- Qué pasó en realidad
- Logs (consola del navegador y terminal del backend)

---

## 🔄 ACTUALIZACIONES

### ¿Cómo actualizo el sistema?

Si recibes una nueva versión:
1. Hacer backup de la base de datos actual
2. Reemplazar archivos del código
3. Actualizar dependencias:
   ```bash
   # Backend
   pip install -r requirements.txt
   
   # Frontend
   npm install
   ```

### ¿Se perderán mis datos al actualizar?

No, si mantienes el archivo `clinical_classification.db`. Siempre haz un backup antes de actualizar.

---

## 💡 MEJORES PRÁCTICAS

### Antes de cargar datos

1. Verifica que el archivo tenga las columnas correctas
2. Revisa que no haya datos personales
3. Haz una copia de respaldo del archivo original

### Después de clasificar

1. Exporta inmediatamente los resultados
2. Revisa los casos de "Prioridad Alta" primero
3. Valida una muestra aleatoria con personal médico
4. Documenta cualquier discrepancia para mejorar las reglas

### Para investigación

1. Documenta la versión del sistema utilizada
2. Guarda los archivos de exportación con fecha
3. Registra cualquier modificación a las reglas
4. Mantén un registro de auditoría

---

## 🆘 ¿MÁS AYUDA?

### Documentación completa
- README.md
- INSTALL.md
- PRUEBAS.md

### API Documentation
http://localhost:8000/docs (cuando el backend esté corriendo)

### Logs del sistema
- Backend: Terminal donde se ejecuta `python main.py`
- Frontend: Consola del navegador (F12 → Console)

---

**¿No encuentras tu pregunta?**

Revisa la documentación completa en README.md o consulta los logs del sistema para mensajes de error específicos.
