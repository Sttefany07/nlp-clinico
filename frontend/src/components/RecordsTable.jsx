import React, { useState, useEffect } from 'react';
import { Filter, Download, Search, Eye } from 'lucide-react';
import { apiService } from '../services/api';
import { getPrioridadColor, getPrioridadIcon, downloadBlob, formatNumber } from '../utils/validators';

const RecordsTable = () => {
  const [registros, setRegistros] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filtro, setFiltro] = useState('todos');
  const [busqueda, setBusqueda] = useState('');
  const [registroSeleccionado, setRegistroSeleccionado] = useState(null);
  const [exportando, setExportando] = useState(false);

  useEffect(() => {
    cargarRegistros();
  }, [filtro]);

  const cargarRegistros = async () => {
    try {
      setLoading(true);
      const prioridadFiltro = filtro !== 'todos' ? filtro : null;
      const data = await apiService.getRegistros(0, 1000, prioridadFiltro);
      setRegistros(data);
    } catch (err) {
      console.error('Error cargando registros:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleExportCSV = async () => {
    try {
      setExportando(true);
      const blob = await apiService.exportarCSV();
      downloadBlob(blob, `clasificacion_${new Date().toISOString().split('T')[0]}.csv`);
    } catch (err) {
      console.error('Error exportando CSV:', err);
      alert('Error al exportar CSV');
    } finally {
      setExportando(false);
    }
  };

  const handleExportExcel = async () => {
    try {
      setExportando(true);
      const blob = await apiService.exportarExcel();
      downloadBlob(blob, `clasificacion_${new Date().toISOString().split('T')[0]}.xlsx`);
    } catch (err) {
      console.error('Error exportando Excel:', err);
      alert('Error al exportar Excel');
    } finally {
      setExportando(false);
    }
  };

  const registrosFiltrados = registros.filter(reg => {
    if (!busqueda) return true;
    const searchLower = busqueda.toLowerCase();
    return (
      reg.id.toString().includes(searchLower) ||
      reg.clasificacion?.prioridad?.toLowerCase().includes(searchLower)
    );
  });

  return (
    <div className="space-y-4">
      {/* Header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <h2 className="text-xl font-bold text-gray-900">Registros Clasificados</h2>
        
        <div className="flex gap-2">
          <button
            onClick={handleExportCSV}
            disabled={exportando || registros.length === 0}
            className="btn-secondary flex items-center gap-2 text-sm"
          >
            <Download className="w-4 h-4" />
            CSV
          </button>
          <button
            onClick={handleExportExcel}
            disabled={exportando || registros.length === 0}
            className="btn-primary flex items-center gap-2 text-sm"
          >
            <Download className="w-4 h-4" />
            Excel
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="card">
        <div className="flex flex-col sm:flex-row gap-4">
          {/* Search */}
          <div className="flex-1">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
              <input
                type="text"
                placeholder="Buscar por ID o prioridad..."
                value={busqueda}
                onChange={(e) => setBusqueda(e.target.value)}
                className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
          </div>

          {/* Priority filter */}
          <div className="flex items-center gap-2">
            <Filter className="w-5 h-5 text-gray-400" />
            <select
              value={filtro}
              onChange={(e) => setFiltro(e.target.value)}
              className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            >
              <option value="todos">Todas las prioridades</option>
              <option value="alta">🔴 Alta</option>
              <option value="media">🟡 Media</option>
              <option value="baja">🟢 Baja</option>
            </select>
          </div>
        </div>
      </div>

      {/* Table */}
      <div className="card overflow-hidden p-0">
        {loading ? (
          <div className="flex items-center justify-center py-12">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
          </div>
        ) : registrosFiltrados.length === 0 ? (
          <div className="text-center py-12 text-gray-500">
            No se encontraron registros
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50 border-b border-gray-200">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    ID
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    IMC
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Presión
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Glucosa
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Prioridad
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Confianza
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Acciones
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {registrosFiltrados.map((registro) => (
                  <tr key={registro.id} className="hover:bg-gray-50 transition-colors">
                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                      #{registro.id}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                      {formatNumber(registro.imc)}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                      {registro.presion_sistolica && registro.presion_diastolica
                        ? `${registro.presion_sistolica}/${registro.presion_diastolica}`
                        : '-'}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                      {registro.glucosa ? `${formatNumber(registro.glucosa)} mg/dL` : '-'}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      {registro.clasificacion ? (
                        <span className={getPrioridadColor(registro.clasificacion.prioridad)}>
                          {getPrioridadIcon(registro.clasificacion.prioridad)}{' '}
                          {registro.clasificacion.prioridad.charAt(0).toUpperCase() + 
                           registro.clasificacion.prioridad.slice(1)}
                        </span>
                      ) : (
                        <span className="text-gray-400">Sin clasificar</span>
                      )}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                      {registro.clasificacion?.nivel_confianza || '-'}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm">
                      <button
                        onClick={() => setRegistroSeleccionado(registro)}
                        className="text-primary-600 hover:text-primary-700 font-medium flex items-center gap-1"
                      >
                        <Eye className="w-4 h-4" />
                        Ver
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* Detail Modal */}
      {registroSeleccionado && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6 border-b border-gray-200">
              <div className="flex items-center justify-between">
                <h3 className="text-xl font-bold text-gray-900">
                  Detalle del Registro #{registroSeleccionado.id}
                </h3>
                <button
                  onClick={() => setRegistroSeleccionado(null)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  ✕
                </button>
              </div>
            </div>

            <div className="p-6 space-y-6">
              {/* Clinical data */}
              <div>
                <h4 className="font-semibold text-gray-900 mb-3">Datos Clínicos</h4>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <p className="text-sm text-gray-500">Peso</p>
                    <p className="font-medium">{formatNumber(registroSeleccionado.peso)} kg</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Talla</p>
                    <p className="font-medium">{formatNumber(registroSeleccionado.talla)} m</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">IMC</p>
                    <p className="font-medium">{formatNumber(registroSeleccionado.imc)}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Perímetro Abdominal</p>
                    <p className="font-medium">
                      {registroSeleccionado.perimetro_abdominal 
                        ? `${formatNumber(registroSeleccionado.perimetro_abdominal)} cm` 
                        : '-'}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Presión Arterial</p>
                    <p className="font-medium">
                      {registroSeleccionado.presion_sistolica && registroSeleccionado.presion_diastolica
                        ? `${registroSeleccionado.presion_sistolica}/${registroSeleccionado.presion_diastolica} mmHg`
                        : '-'}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Pulso</p>
                    <p className="font-medium">
                      {registroSeleccionado.pulso ? `${registroSeleccionado.pulso} ppm` : '-'}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Glucosa</p>
                    <p className="font-medium">
                      {registroSeleccionado.glucosa 
                        ? `${formatNumber(registroSeleccionado.glucosa)} mg/dL` 
                        : '-'}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Momento Glucosa</p>
                    <p className="font-medium">{registroSeleccionado.momento_glucosa || '-'}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">HbA1c</p>
                    <p className="font-medium">
                      {registroSeleccionado.hba1c 
                        ? `${formatNumber(registroSeleccionado.hba1c)}%` 
                        : '-'}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-500">Colesterol Total</p>
                    <p className="font-medium">
                      {registroSeleccionado.colesterol_total 
                        ? `${formatNumber(registroSeleccionado.colesterol_total)} mg/dL` 
                        : '-'}
                    </p>
                  </div>
                </div>
              </div>

              {/* Classification */}
              {registroSeleccionado.clasificacion && (
                <div>
                  <h4 className="font-semibold text-gray-900 mb-3">Clasificación</h4>
                  <div className="space-y-3">
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-gray-500">Prioridad</span>
                      <span className={getPrioridadColor(registroSeleccionado.clasificacion.prioridad)}>
                        {getPrioridadIcon(registroSeleccionado.clasificacion.prioridad)}{' '}
                        {registroSeleccionado.clasificacion.prioridad.toUpperCase()}
                      </span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-gray-500">Nivel de Confianza</span>
                      <span className="font-medium">
                        {registroSeleccionado.clasificacion.nivel_confianza}
                      </span>
                    </div>
                    <div>
                      <p className="text-sm text-gray-500 mb-2">Motivos</p>
                      <ul className="space-y-1">
                        {registroSeleccionado.clasificacion.motivos && 
                         registroSeleccionado.clasificacion.motivos.map((motivo, idx) => (
                          <li key={idx} className="text-sm text-gray-700">
                            • {motivo}
                          </li>
                        ))}
                      </ul>
                    </div>
                    <div className="p-3 bg-blue-50 rounded-lg">
                      <p className="text-sm text-gray-700">
                        <strong>Acción Sugerida:</strong>{' '}
                        {registroSeleccionado.clasificacion.accion_sugerida}
                      </p>
                    </div>
                  </div>
                </div>
              )}
            </div>

            <div className="p-6 border-t border-gray-200 bg-gray-50">
              <button
                onClick={() => setRegistroSeleccionado(null)}
                className="btn-secondary w-full"
              >
                Cerrar
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default RecordsTable;
