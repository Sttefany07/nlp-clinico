/**
 * Validadores para datos clínicos
 */

export const validators = {
  // Validar peso (kg)
  peso: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 20 || num > 200) return { valid: false, error: 'Rango: 20-200 kg' };
    return { valid: true };
  },

  // Validar talla (metros)
  talla: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 1.0 || num > 2.2) return { valid: false, error: 'Rango: 1.0-2.2 m' };
    return { valid: true };
  },

  // Validar IMC
  imc: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 10 || num > 60) return { valid: false, error: 'Rango: 10-60' };
    return { valid: true };
  },

  // Validar perímetro abdominal (cm)
  perimetroAbdominal: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 50 || num > 200) return { valid: false, error: 'Rango: 50-200 cm' };
    return { valid: true };
  },

  // Validar presión sistólica (mmHg)
  presionSistolica: (value) => {
    if (!value) return { valid: true };
    const num = parseInt(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 60 || num > 250) return { valid: false, error: 'Rango: 60-250 mmHg' };
    return { valid: true };
  },

  // Validar presión diastólica (mmHg)
  presionDiastolica: (value) => {
    if (!value) return { valid: true };
    const num = parseInt(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 30 || num > 150) return { valid: false, error: 'Rango: 30-150 mmHg' };
    return { valid: true };
  },

  // Validar pulso (ppm)
  pulso: (value) => {
    if (!value) return { valid: true };
    const num = parseInt(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 30 || num > 200) return { valid: false, error: 'Rango: 30-200 ppm' };
    return { valid: true };
  },

  // Validar glucosa (mg/dL)
  glucosa: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 40 || num > 600) return { valid: false, error: 'Rango: 40-600 mg/dL' };
    return { valid: true };
  },

  // Validar HbA1c (%)
  hba1c: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 3 || num > 20) return { valid: false, error: 'Rango: 3-20%' };
    return { valid: true };
  },

  // Validar colesterol (mg/dL)
  colesterol: (value) => {
    if (!value) return { valid: true };
    const num = parseFloat(value);
    if (isNaN(num)) return { valid: false, error: 'Debe ser un número' };
    if (num < 50 || num > 500) return { valid: false, error: 'Rango: 50-500 mg/dL' };
    return { valid: true };
  },
};

/**
 * Calcular IMC
 */
export const calcularIMC = (peso, talla) => {
  if (!peso || !talla) return null;
  const pesoNum = parseFloat(peso);
  const tallaNum = parseFloat(talla);
  if (isNaN(pesoNum) || isNaN(tallaNum) || tallaNum === 0) return null;
  return (pesoNum / (tallaNum * tallaNum)).toFixed(2);
};

/**
 * Formatear número con decimales
 */
export const formatNumber = (num, decimals = 2) => {
  if (num === null || num === undefined) return '-';
  return parseFloat(num).toFixed(decimals);
};

/**
 * Obtener color de badge según prioridad
 */
export const getPrioridadColor = (prioridad) => {
  const colors = {
    alta: 'badge-alta',
    media: 'badge-media',
    baja: 'badge-baja',
  };
  return colors[prioridad] || 'bg-gray-100 text-gray-800';
};

/**
 * Obtener icono según prioridad
 */
export const getPrioridadIcon = (prioridad) => {
  const icons = {
    alta: '🔴',
    media: '🟡',
    baja: '🟢',
  };
  return icons[prioridad] || '⚪';
};

/**
 * Descargar archivo blob
 */
export const downloadBlob = (blob, filename) => {
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  window.URL.revokeObjectURL(url);
};
