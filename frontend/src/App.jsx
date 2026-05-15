import React, { useState, useEffect } from 'react';
import { Activity, Database, BarChart3, FileText } from 'lucide-react';
import FileUpload from './components/FileUpload';
import Dashboard from './components/Dashboard';
import RecordsTable from './components/RecordsTable';
import { apiService } from './services/api';

function App() {
  const [activeTab, setActiveTab] = useState('upload');
  const [apiStatus, setApiStatus] = useState('checking');
  const [refreshKey, setRefreshKey] = useState(0);

  useEffect(() => {
    checkApiHealth();
  }, []);

  const checkApiHealth = async () => {
    try {
      await apiService.healthCheck();
      setApiStatus('connected');
    } catch (error) {
      setApiStatus('error');
    }
  };

  const handleUploadSuccess = () => {
    // Refresh dashboard and records
    setRefreshKey(prev => prev + 1);
    // Switch to dashboard tab
    setActiveTab('dashboard');
  };

  const tabs = [
    { id: 'upload', label: 'Cargar Datos', icon: Database },
    { id: 'dashboard', label: 'Dashboard', icon: BarChart3 },
    { id: 'records', label: 'Registros', icon: FileText },
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-primary-600 rounded-lg flex items-center justify-center">
                <Activity className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-lg font-bold text-gray-900">
                  Sistema de Clasificación Clínica
                </h1>
                <p className="text-xs text-gray-500">
                  Priorización de Pacientes - Consulta Externa
                </p>
              </div>
            </div>

            {/* API Status */}
            <div className="flex items-center gap-2">
              <div className={`w-2 h-2 rounded-full ${
                apiStatus === 'connected' ? 'bg-green-500' : 
                apiStatus === 'error' ? 'bg-red-500' : 
                'bg-yellow-500'
              }`}></div>
              <span className="text-sm text-gray-600">
                {apiStatus === 'connected' ? 'Conectado' : 
                 apiStatus === 'error' ? 'Desconectado' : 
                 'Verificando...'}
              </span>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation Tabs */}
      <div className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <nav className="flex space-x-8">
            {tabs.map((tab) => {
              const Icon = tab.icon;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`
                    flex items-center gap-2 px-3 py-4 border-b-2 font-medium text-sm transition-colors
                    ${activeTab === tab.id
                      ? 'border-primary-600 text-primary-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                    }
                  `}
                >
                  <Icon className="w-5 h-5" />
                  {tab.label}
                </button>
              );
            })}
          </nav>
        </div>
      </div>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {apiStatus === 'error' && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
            <div className="flex items-center gap-3">
              <div className="flex-shrink-0">
                <svg className="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                </svg>
              </div>
              <div>
                <h3 className="text-sm font-medium text-red-800">
                  Error de conexión con el servidor
                </h3>
                <p className="mt-1 text-sm text-red-700">
                  Asegúrese de que el backend esté ejecutándose en http://localhost:8000
                </p>
                <button
                  onClick={checkApiHealth}
                  className="mt-2 text-sm font-medium text-red-600 hover:text-red-500"
                >
                  Reintentar conexión
                </button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'upload' && (
          <FileUpload onUploadSuccess={handleUploadSuccess} />
        )}

        {activeTab === 'dashboard' && (
          <Dashboard key={refreshKey} />
        )}

        {activeTab === 'records' && (
          <RecordsTable key={refreshKey} />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="text-center">
            <p className="text-sm text-gray-600">
              Sistema de Clasificación Clínica Inicial v1.0
            </p>
            <p className="text-xs text-gray-500 mt-1">
              Desarrollo de un sistema automatizado de clasificación clínica para la priorización 
              de pacientes en consulta externa
            </p>
            <div className="mt-3 p-3 bg-blue-50 rounded-lg inline-block">
              <p className="text-xs text-blue-900">
                ⚕️ Este sistema NO emite diagnósticos médicos. Es una herramienta de apoyo que requiere 
                validación por personal de salud calificado.
              </p>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
