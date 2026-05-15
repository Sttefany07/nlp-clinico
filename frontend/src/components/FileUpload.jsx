import React, { useState } from 'react';
import { Upload, FileSpreadsheet, AlertCircle, CheckCircle2 } from 'lucide-react';
import { apiService } from '../services/api';

const FileUpload = ({ onUploadSuccess }) => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadResult, setUploadResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      // Validar tipo de archivo
      const validTypes = [
        'application/vnd.ms-excel',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        'text/csv'
      ];
      
      if (validTypes.includes(selectedFile.type) || 
          selectedFile.name.endsWith('.csv') || 
          selectedFile.name.endsWith('.xlsx') || 
          selectedFile.name.endsWith('.xls')) {
        setFile(selectedFile);
        setError(null);
        setUploadResult(null);
      } else {
        setError('Por favor seleccione un archivo CSV o Excel (.xlsx, .xls)');
        setFile(null);
      }
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Por favor seleccione un archivo');
      return;
    }

    setUploading(true);
    setError(null);
    setUploadResult(null);

    try {
      const result = await apiService.uploadDataset(file);
      setUploadResult(result);
      
      // Notificar al componente padre
      if (onUploadSuccess) {
        onUploadSuccess(result);
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Error al cargar el archivo. Por favor intente nuevamente.');
    } finally {
      setUploading(false);
    }
  };

  const resetUpload = () => {
    setFile(null);
    setUploadResult(null);
    setError(null);
  };

  return (
    <div className="card">
      <div className="flex items-center gap-3 mb-4">
        <Upload className="w-6 h-6 text-primary-600" />
        <h2 className="text-xl font-bold text-gray-900">Cargar Dataset</h2>
      </div>

      {!uploadResult ? (
        <div className="space-y-4">
          {/* Drop zone */}
          <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-primary-400 transition-colors">
            <FileSpreadsheet className="w-12 h-12 text-gray-400 mx-auto mb-4" />
            <label htmlFor="file-upload" className="cursor-pointer">
              <span className="text-primary-600 hover:text-primary-700 font-medium">
                Seleccionar archivo
              </span>
              <span className="text-gray-600"> o arrastrar aquí</span>
            </label>
            <input
              id="file-upload"
              type="file"
              className="hidden"
              accept=".csv,.xlsx,.xls"
              onChange={handleFileChange}
            />
            <p className="text-sm text-gray-500 mt-2">
              Formatos soportados: CSV, Excel (.xlsx, .xls)
            </p>
          </div>

          {/* Selected file */}
          {file && (
            <div className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
              <div className="flex items-center gap-3">
                <FileSpreadsheet className="w-5 h-5 text-primary-600" />
                <div>
                  <p className="font-medium text-gray-900">{file.name}</p>
                  <p className="text-sm text-gray-500">
                    {(file.size / 1024).toFixed(2)} KB
                  </p>
                </div>
              </div>
              <button
                onClick={resetUpload}
                className="text-sm text-red-600 hover:text-red-700 font-medium"
              >
                Quitar
              </button>
            </div>
          )}

          {/* Error message */}
          {error && (
            <div className="flex items-start gap-3 p-4 bg-red-50 border border-red-200 rounded-lg">
              <AlertCircle className="w-5 h-5 text-red-600 flex-shrink-0 mt-0.5" />
              <div className="flex-1">
                <p className="text-sm font-medium text-red-900">Error</p>
                <p className="text-sm text-red-700 mt-1">{error}</p>
              </div>
            </div>
          )}

          {/* Upload button */}
          <button
            onClick={handleUpload}
            disabled={!file || uploading}
            className="btn-primary w-full flex items-center justify-center gap-2"
          >
            {uploading ? (
              <>
                <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                Procesando...
              </>
            ) : (
              <>
                <Upload className="w-5 h-5" />
                Cargar y Clasificar
              </>
            )}
          </button>
        </div>
      ) : (
        <div className="space-y-4">
          {/* Success message */}
          <div className="flex items-start gap-3 p-4 bg-green-50 border border-green-200 rounded-lg">
            <CheckCircle2 className="w-5 h-5 text-green-600 flex-shrink-0 mt-0.5" />
            <div className="flex-1">
              <p className="text-sm font-medium text-green-900">
                ¡Carga exitosa!
              </p>
              <p className="text-sm text-green-700 mt-1">
                {uploadResult.mensaje}
              </p>
            </div>
          </div>

          {/* Statistics */}
          <div className="grid grid-cols-3 gap-4">
            <div className="bg-blue-50 p-4 rounded-lg">
              <p className="text-sm text-blue-600 font-medium">Procesados</p>
              <p className="text-2xl font-bold text-blue-900 mt-1">
                {uploadResult.registros_procesados}
              </p>
            </div>
            <div className="bg-green-50 p-4 rounded-lg">
              <p className="text-sm text-green-600 font-medium">Exitosos</p>
              <p className="text-2xl font-bold text-green-900 mt-1">
                {uploadResult.registros_exitosos}
              </p>
            </div>
            <div className="bg-red-50 p-4 rounded-lg">
              <p className="text-sm text-red-600 font-medium">Fallidos</p>
              <p className="text-2xl font-bold text-red-900 mt-1">
                {uploadResult.registros_fallidos}
              </p>
            </div>
          </div>

          {/* Errors if any */}
          {uploadResult.errores && uploadResult.errores.length > 0 && (
            <div className="p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
              <p className="text-sm font-medium text-yellow-900 mb-2">
                Errores encontrados:
              </p>
              <ul className="text-sm text-yellow-700 space-y-1">
                {uploadResult.errores.map((err, idx) => (
                  <li key={idx} className="truncate">• {err}</li>
                ))}
              </ul>
            </div>
          )}

          {/* New upload button */}
          <button
            onClick={resetUpload}
            className="btn-secondary w-full"
          >
            Cargar otro archivo
          </button>
        </div>
      )}

      {/* Disclaimer */}
      <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-lg">
        <p className="text-sm text-blue-900">
          ⚕️ <strong>Importante:</strong> Este sistema realiza clasificación clínica inicial 
          para priorización. No emite diagnósticos médicos. Requiere validación por personal de salud.
        </p>
      </div>
    </div>
  );
};

export default FileUpload;
