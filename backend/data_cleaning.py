"""
Módulo de limpieza y normalización de datos clínicos
"""
import pandas as pd
import numpy as np
from typing import Dict, Tuple, List

class DataCleaner:
    """
    Limpiador de datos clínicos del dataset
    """
    
    def __init__(self):
        self.errores = []
        self.warnings = []
    
    def limpiar_dataset(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
        """
        Limpiar y normalizar el dataset completo
        
        Args:
            df: DataFrame con datos crudos
            
        Returns:
            Tupla con (DataFrame limpio, estadísticas de limpieza)
        """
        self.errores = []
        self.warnings = []
        
        df_clean = df.copy()
        
        # 1. Convertir columnas numéricas guardadas como string
        df_clean = self._convertir_columnas_numericas(df_clean)
        
        # 2. Separar presión arterial
        df_clean = self._separar_presion(df_clean)
        
        # 3. Normalizar momento de glucosa
        df_clean = self._normalizar_momento_glucosa(df_clean)
        
        # 4. Validar y limpiar rangos
        df_clean = self._validar_rangos(df_clean)
        
        # 5. Calcular o validar IMC
        df_clean = self._calcular_validar_imc(df_clean)
        
        # 6. Marcar registros completos/inconsistentes
        df_clean = self._marcar_calidad_datos(df_clean)
        
        # Estadísticas de limpieza
        estadisticas = {
            "registros_originales": len(df),
            "registros_procesados": len(df_clean),
            "errores": len(self.errores),
            "warnings": len(self.warnings),
            "lista_errores": self.errores[:10],  # Primeros 10 errores
            "lista_warnings": self.warnings[:10]  # Primeros 10 warnings
        }
        
        return df_clean, estadisticas
    
    def _convertir_columnas_numericas(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Convertir columnas que están como string a numéricas
        """
        columnas_numericas = {
            'IMC': 'float',
            'P.Abd': 'float',
            'Pulso': 'int',
            'Glucosa': 'float',
            'HbA1c': 'float',
            'Col.Total': 'float',
            'LDL': 'float',
            'HDL': 'float',
            'Trig': 'float'
        }
        
        for col, tipo in columnas_numericas.items():
            if col in df.columns:
                # Reemplazar '-' por NaN
                df[col] = df[col].replace('-', np.nan)
                
                # Convertir a numérico
                try:
                    if tipo == 'float':
                        df[col] = pd.to_numeric(df[col], errors='coerce')
                    elif tipo == 'int':
                        df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')
                except Exception as e:
                    self.errores.append(f"Error convirtiendo columna {col}: {str(e)}")
        
        return df
    
    def _separar_presion(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Separar presión arterial en sistólica y diastólica
        """
        if 'Presión' not in df.columns:
            self.errores.append("Columna 'Presión' no encontrada")
            return df
        
        try:
            # Separar por '/'
            presion_split = df['Presión'].str.split('/', expand=True)
            
            if presion_split.shape[1] >= 2:
                df['presion_sistolica'] = pd.to_numeric(presion_split[0], errors='coerce').astype('Int64')
                df['presion_diastolica'] = pd.to_numeric(presion_split[1], errors='coerce').astype('Int64')
            else:
                self.errores.append("Formato de presión arterial inválido")
        
        except Exception as e:
            self.errores.append(f"Error separando presión arterial: {str(e)}")
        
        return df
    
    def _normalizar_momento_glucosa(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Normalizar valores de la columna Momento
        """
        if 'Momento' not in df.columns:
            return df
        
        # Mapeo de valores
        mapeo_momento = {
            'AYUNAS': 'AYUNAS',
            'POST': 'POST',
            'POSTPRANDIAL': 'POST',
            'ALEATORIA': 'ALEATORIA',
            '-': None,
            '': None
        }
        
        df['momento_glucosa_normalizado'] = df['Momento'].str.upper().map(mapeo_momento)
        
        return df
    
    def _validar_rangos(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Validar que los valores estén en rangos clínicamente plausibles
        """
        validaciones = {
            'Peso': (20, 200),
            'Talla': (1.0, 2.2),
            'IMC': (10, 60),
            'P.Abd': (50, 200),
            'presion_sistolica': (60, 250),
            'presion_diastolica': (30, 150),
            'Pulso': (30, 200),
            'Glucosa': (40, 600),
            'HbA1c': (3, 20),
            'Col.Total': (50, 500)
        }
        
        for col, (min_val, max_val) in validaciones.items():
            if col in df.columns:
                # Contar valores fuera de rango
                fuera_rango = ((df[col] < min_val) | (df[col] > max_val)) & df[col].notna()
                num_fuera = fuera_rango.sum()
                
                if num_fuera > 0:
                    self.warnings.append(
                        f"{col}: {num_fuera} valores fuera del rango [{min_val}, {max_val}]"
                    )
                    
                    # Marcar como inválidos (opcional: podrías eliminarlos o corregirlos)
                    # Por ahora solo advertimos
        
        return df
    
    def _calcular_validar_imc(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calcular IMC si no existe o validar si ya existe
        """
        if 'Peso' not in df.columns or 'Talla' not in df.columns:
            self.warnings.append("No se puede calcular IMC: faltan columnas Peso o Talla")
            return df
        
        # Calcular IMC
        df['imc_calculado'] = df['Peso'] / (df['Talla'] ** 2)
        
        # Si IMC ya existe, comparar
        if 'IMC' in df.columns:
            # Calcular diferencia
            df['imc_diferencia'] = abs(df['IMC'] - df['imc_calculado'])
            
            # Advertir si hay diferencias significativas (>1.0)
            diferencias_grandes = (df['imc_diferencia'] > 1.0) & df['imc_diferencia'].notna()
            num_dif = diferencias_grandes.sum()
            
            if num_dif > 0:
                self.warnings.append(
                    f"IMC: {num_dif} registros con diferencia >1.0 entre IMC reportado y calculado"
                )
            
            # Usar el IMC calculado como fuente de verdad
            df['imc_final'] = df['imc_calculado']
        else:
            df['imc_final'] = df['imc_calculado']
        
        return df
    
    def _marcar_calidad_datos(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Marcar registros como completos/incompletos y consistentes/inconsistentes
        """
        # Columnas esenciales para clasificación
        columnas_esenciales = [
            'Peso', 'Talla', 'imc_final', 'P.Abd',
            'presion_sistolica', 'presion_diastolica', 'Pulso',
            'Glucosa', 'momento_glucosa_normalizado'
        ]
        
        # Contar datos faltantes en columnas esenciales
        columnas_disponibles = [col for col in columnas_esenciales if col in df.columns]
        df['datos_faltantes'] = df[columnas_disponibles].isna().sum(axis=1)
        
        # Marcar como completo si tiene al menos 6 de 9 variables esenciales
        df['datos_completos'] = (df['datos_faltantes'] <= 3).astype(int)
        
        # Marcar inconsistencias (valores fuera de rango)
        df['datos_inconsistentes'] = 0
        
        # Verificar rangos clínicos
        if 'Peso' in df.columns:
            df.loc[(df['Peso'] < 20) | (df['Peso'] > 200), 'datos_inconsistentes'] = 1
        
        if 'Talla' in df.columns:
            # Nota: Talla ya está en metros en este dataset
            df.loc[(df['Talla'] < 1.0) | (df['Talla'] > 2.2), 'datos_inconsistentes'] = 1
        
        if 'presion_sistolica' in df.columns:
            df.loc[(df['presion_sistolica'] < 60) | (df['presion_sistolica'] > 250), 'datos_inconsistentes'] = 1
        
        return df
    
    def preparar_para_clasificacion(self, df: pd.DataFrame) -> List[Dict]:
        """
        Preparar datos limpios para el motor de clasificación
        
        Returns:
            Lista de diccionarios con datos normalizados
        """
        registros = []
        
        for idx, row in df.iterrows():
            registro = {
                'peso': row.get('Peso'),
                'talla': row.get('Talla'),
                'imc': row.get('imc_final'),
                'perimetro_abdominal': row.get('P.Abd'),
                'presion_sistolica': int(row.get('presion_sistolica')) if pd.notna(row.get('presion_sistolica')) else None,
                'presion_diastolica': int(row.get('presion_diastolica')) if pd.notna(row.get('presion_diastolica')) else None,
                'pulso': int(row.get('Pulso')) if pd.notna(row.get('Pulso')) else None,
                'glucosa': row.get('Glucosa'),
                'momento_glucosa': row.get('momento_glucosa_normalizado'),
                'hba1c': row.get('HbA1c'),
                'colesterol_total': row.get('Col.Total'),
                'ldl': row.get('LDL'),
                'hdl': row.get('HDL'),
                'trigliceridos': row.get('Trig'),
                'datos_completos': int(row.get('datos_completos', 0)),
                'datos_inconsistentes': int(row.get('datos_inconsistentes', 0))
            }
            
            # Convertir NaN a None
            registro = {k: (None if pd.isna(v) else v) for k, v in registro.items()}
            
            registros.append(registro)
        
        return registros


# Instancia global del limpiador
limpiador = DataCleaner()


def limpiar_y_preparar_dataset(df: pd.DataFrame) -> Tuple[List[Dict], Dict]:
    """
    Función helper para limpiar y preparar dataset
    """
    df_limpio, stats = limpiador.limpiar_dataset(df)
    registros = limpiador.preparar_para_clasificacion(df_limpio)
    return registros, stats
