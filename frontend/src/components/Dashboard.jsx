import React, { useState, useEffect } from 'react';
import { 
  Activity, 
  AlertCircle, 
  CheckCircle, 
  TrendingUp,
  Users,
  FileText,
  Database
} from 'lucide-react';
import { apiService } from '../services/api';

const Dashboard = () => {
  const [estadisticas, setEstadisticas] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    cargarEstadisticas();
  }, []);

  const cargarEstadisticas = async () => {
    try {
      setLoading(true);
      const data = await apiService.getEstadisticas();
      setEstadisticas(data);
      setError(null);
    } catch (err) {
      setError('Error al cargar estadísticas');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="card">
        <div className="flex items-center justify-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="card">
        <div className="flex items-center gap-3 text-red-600">
          <AlertCircle className="w-5 h-5" />
          <p>{error}</p>
        </div>
      </div>
    );
  }

  if (!estadisticas) {
    return (
      <div className="card">
        <p className="text-gray-500 text-center py-8">
          No hay datos disponibles. Cargue un dataset para ver estadísticas.
        </p>
      </div>
    );
  }

  const porcentajeAlta = estadisticas.total_registros > 0 
    ? ((estadisticas.prioridad_alta / estadisticas.total_registros) * 100).toFixed(1)
    : 0;
  
  const porcentajeMedia = estadisticas.total_registros > 0 
    ? ((estadisticas.prioridad_media / estadisticas.total_registros) * 100).toFixed(1)
    : 0;
  
  const porcentajeBaja = estadisticas.total_registros > 0 
    ? ((estadisticas.prioridad_baja / estadisticas.total_registros) * 100).toFixed(1)
    : 0;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center gap-3">
        <Activity className="w-6 h-6 text-primary-600" />
        <h2 className="text-xl font-bold text-gray-900">Dashboard de Clasificación</h2>
      </div>

      {/* Main stats */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {/* Total registros */}
        <div className="card bg-gradient-to-br from-blue-500 to-blue-600 text-white">
          <div className="flex items-start justify-between">
            <div>
              <p className="text-blue-100 text-sm font-medium">Total Registros</p>
              <p className="text-3xl font-bold mt-2">{estadisticas.total_registros}</p>
            </div>
            <Database className="w-8 h-8 text-blue-200" />
          </div>
        </div>

        {/* Prioridad Alta */}
        <div className="card bg-gradient-to-br from-red-500 to-red-600 text-white">
          <div className="flex items-start justify-between">
            <div>
              <p className="text-red-100 text-sm font-medium">Prioridad Alta</p>
              <p className="text-3xl font-bold mt-2">{estadisticas.prioridad_alta}</p>
              <p className="text-red-100 text-sm mt-1">{porcentajeAlta}% del total</p>
            </div>
            <AlertCircle className="w-8 h-8 text-red-200" />
          </div>
        </div>

        {/* Prioridad Media */}
        <div className="card bg-gradient-to-br from-yellow-500 to-yellow-600 text-white">
          <div className="flex items-start justify-between">
            <div>
              <p className="text-yellow-100 text-sm font-medium">Prioridad Media</p>
              <p className="text-3xl font-bold mt-2">{estadisticas.prioridad_media}</p>
              <p className="text-yellow-100 text-sm mt-1">{porcentajeMedia}% del total</p>
            </div>
            <TrendingUp className="w-8 h-8 text-yellow-200" />
          </div>
        </div>

        {/* Prioridad Baja */}
        <div className="card bg-gradient-to-br from-green-500 to-green-600 text-white">
          <div className="flex items-start justify-between">
            <div>
              <p className="text-green-100 text-sm font-medium">Prioridad Baja</p>
              <p className="text-3xl font-bold mt-2">{estadisticas.prioridad_baja}</p>
              <p className="text-green-100 text-sm mt-1">{porcentajeBaja}% del total</p>
            </div>
            <CheckCircle className="w-8 h-8 text-green-200" />
          </div>
        </div>
      </div>

      {/* Data quality */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Datos completos */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="font-semibold text-gray-900">Calidad de Datos</h3>
            <FileText className="w-5 h-5 text-gray-400" />
          </div>
          <div className="space-y-3">
            <div>
              <div className="flex justify-between text-sm mb-1">
                <span className="text-gray-600">Datos Completos</span>
                <span className="font-semibold text-green-600">
                  {estadisticas.porcentaje_datos_completos}%
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-green-500 h-2 rounded-full transition-all"
                  style={{ width: `${estadisticas.porcentaje_datos_completos}%` }}
                ></div>
              </div>
            </div>
            <div>
              <div className="flex justify-between text-sm mb-1">
                <span className="text-gray-600">Datos Inconsistentes</span>
                <span className="font-semibold text-red-600">
                  {estadisticas.porcentaje_datos_inconsistentes}%
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-red-500 h-2 rounded-full transition-all"
                  style={{ width: `${estadisticas.porcentaje_datos_inconsistentes}%` }}
                ></div>
              </div>
            </div>
          </div>
        </div>

        {/* Clinical averages */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="font-semibold text-gray-900">Promedios Clínicos</h3>
            <Activity className="w-5 h-5 text-gray-400" />
          </div>
          <div className="space-y-3">
            {estadisticas.promedio_imc && (
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">IMC Promedio</span>
                <span className="font-semibold text-gray-900">
                  {estadisticas.promedio_imc} kg/m²
                </span>
              </div>
            )}
            {estadisticas.promedio_presion_sistolica && (
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Presión Sistólica Promedio</span>
                <span className="font-semibold text-gray-900">
                  {estadisticas.promedio_presion_sistolica} mmHg
                </span>
              </div>
            )}
            {estadisticas.promedio_glucosa && (
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Glucosa Promedio</span>
                <span className="font-semibold text-gray-900">
                  {estadisticas.promedio_glucosa} mg/dL
                </span>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Distribution chart */}
      <div className="card">
        <h3 className="font-semibold text-gray-900 mb-4">Distribución de Prioridades</h3>
        <div className="space-y-2">
          <div className="flex items-center gap-3">
            <div className="w-24 text-sm text-gray-600">Alta</div>
            <div className="flex-1 bg-gray-200 rounded-full h-8 relative overflow-hidden">
              <div 
                className="bg-red-500 h-8 rounded-full flex items-center justify-end pr-3 text-white text-sm font-semibold transition-all"
                style={{ width: `${porcentajeAlta}%` }}
              >
                {estadisticas.prioridad_alta > 0 && `${estadisticas.prioridad_alta} (${porcentajeAlta}%)`}
              </div>
            </div>
          </div>
          <div className="flex items-center gap-3">
            <div className="w-24 text-sm text-gray-600">Media</div>
            <div className="flex-1 bg-gray-200 rounded-full h-8 relative overflow-hidden">
              <div 
                className="bg-yellow-500 h-8 rounded-full flex items-center justify-end pr-3 text-white text-sm font-semibold transition-all"
                style={{ width: `${porcentajeMedia}%` }}
              >
                {estadisticas.prioridad_media > 0 && `${estadisticas.prioridad_media} (${porcentajeMedia}%)`}
              </div>
            </div>
          </div>
          <div className="flex items-center gap-3">
            <div className="w-24 text-sm text-gray-600">Baja</div>
            <div className="flex-1 bg-gray-200 rounded-full h-8 relative overflow-hidden">
              <div 
                className="bg-green-500 h-8 rounded-full flex items-center justify-end pr-3 text-white text-sm font-semibold transition-all"
                style={{ width: `${porcentajeBaja}%` }}
              >
                {estadisticas.prioridad_baja > 0 && `${estadisticas.prioridad_baja} (${porcentajeBaja}%)`}
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Disclaimer */}
      <div className="card bg-blue-50 border-blue-200">
        <p className="text-sm text-blue-900">
          ⚕️ <strong>Clasificación clínica inicial generada por el sistema.</strong> Requiere validación por personal de salud.
          Este sistema NO emite diagnósticos médicos definitivos.
        </p>
      </div>
    </div>
  );
};

export default Dashboard;
