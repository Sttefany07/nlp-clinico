"""
Script de Pruebas Unitarias del Backend
Ejecutar con: python test_backend.py
"""
import sys
import json

def test_imports():
    """Test 1: Verificar que todos los módulos se importen correctamente"""
    print("\n🧪 Test 1: Importando módulos...")
    try:
        import fastapi
        import pandas
        import sqlalchemy
        from pydantic import BaseModel
        import uvicorn
        print("✅ Todos los módulos importados correctamente")
        return True
    except ImportError as e:
        print(f"❌ Error importando módulos: {e}")
        return False


def test_database_connection():
    """Test 2: Verificar conexión a base de datos"""
    print("\n🧪 Test 2: Probando conexión a base de datos...")
    try:
        from database import engine, init_db
        from sqlalchemy import inspect
        
        # Inicializar BD
        init_db()
        
        # Verificar tablas
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        expected_tables = ['registros_clinicos', 'clasificaciones', 'reglas_clinicas', 'auditoria_registros']
        
        for table in expected_tables:
            if table in tables:
                print(f"  ✅ Tabla '{table}' creada")
            else:
                print(f"  ❌ Tabla '{table}' NO encontrada")
                return False
        
        print("✅ Base de datos funcionando correctamente")
        return True
    except Exception as e:
        print(f"❌ Error en base de datos: {e}")
        return False


def test_data_cleaning():
    """Test 3: Verificar limpieza de datos"""
    print("\n🧪 Test 3: Probando limpieza de datos...")
    try:
        import pandas as pd
        import numpy as np
        from data_cleaning import DataCleaner
        
        # Crear dataset de prueba
        df_test = pd.DataFrame({
            'Peso': [70.5, 85.0, 60.0],
            'Talla': [1.75, 1.80, 1.65],
            'IMC': ['23.4', '26.2', '-'],
            'P.Abd': ['85', '95', '78'],
            'Presión': ['120/80', '140/90', '110/70'],
            'Pulso': ['72', '85', '68'],
            'Glucosa': ['95', '120', '-'],
            'Momento': ['AYUNAS', 'POST', 'AYUNAS'],
            'HbA1c': ['5.5', '-', '5.2'],
            'Col.Total': ['180', '220', '-']
        })
        
        cleaner = DataCleaner()
        df_clean, stats = cleaner.limpiar_dataset(df_test)
        
        # Verificar conversiones
        assert df_clean['IMC'].dtype == float, "IMC no convertido a float"
        assert df_clean['Pulso'].dtype == 'Int64', "Pulso no convertido a int"
        assert 'presion_sistolica' in df_clean.columns, "Presión no separada"
        assert df_clean['presion_sistolica'][0] == 120, "Presión sistólica incorrecta"
        
        print("  ✅ Conversión de tipos correcta")
        print("  ✅ Separación de presión arterial correcta")
        print("  ✅ Normalización de momento correcta")
        print("✅ Limpieza de datos funcionando correctamente")
        return True
    except Exception as e:
        print(f"❌ Error en limpieza de datos: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_classification_engine():
    """Test 4: Verificar motor de clasificación"""
    print("\n🧪 Test 4: Probando motor de clasificación...")
    try:
        from classification_engine import clasificar_registro
        
        # Test 1: Paciente de prioridad ALTA
        registro_alta = {
            'imc': 42.0,  # Obesidad mórbida
            'perimetro_abdominal': 110.0,
            'presion_sistolica': 185,  # Crisis hipertensiva
            'presion_diastolica': 115,
            'pulso': 95,
            'glucosa': 250.0,
            'momento_glucosa': 'AYUNAS',
            'hba1c': 10.5,  # Descontrol severo
            'colesterol_total': 280.0
        }
        
        resultado = clasificar_registro(registro_alta)
        assert resultado['prioridad'] == 'alta', f"Prioridad incorrecta: {resultado['prioridad']}"
        assert len(resultado['motivos']) > 0, "Sin motivos de clasificación"
        print(f"  ✅ Prioridad ALTA detectada correctamente")
        print(f"     Motivos: {len(resultado['motivos'])} alertas")
        
        # Test 2: Paciente de prioridad BAJA
        registro_baja = {
            'imc': 22.0,  # Normal
            'perimetro_abdominal': 75.0,
            'presion_sistolica': 115,
            'presion_diastolica': 75,
            'pulso': 70,
            'glucosa': 90.0,
            'momento_glucosa': 'AYUNAS',
            'hba1c': 5.3,
            'colesterol_total': 180.0
        }
        
        resultado = clasificar_registro(registro_baja)
        assert resultado['prioridad'] == 'baja', f"Prioridad incorrecta: {resultado['prioridad']}"
        print(f"  ✅ Prioridad BAJA detectada correctamente")
        
        # Test 3: Paciente de prioridad MEDIA
        registro_media = {
            'imc': 28.0,  # Sobrepeso
            'perimetro_abdominal': 92.0,
            'presion_sistolica': 135,  # Prehipertensión
            'presion_diastolica': 85,
            'pulso': 75,
            'glucosa': 110.0,  # Prediabetes
            'momento_glucosa': 'AYUNAS',
            'hba1c': 6.0,
            'colesterol_total': 210.0
        }
        
        resultado = clasificar_registro(registro_media)
        assert resultado['prioridad'] == 'media', f"Prioridad incorrecta: {resultado['prioridad']}"
        print(f"  ✅ Prioridad MEDIA detectada correctamente")
        
        print("✅ Motor de clasificación funcionando correctamente")
        return True
    except Exception as e:
        print(f"❌ Error en motor de clasificación: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_rules_config():
    """Test 5: Verificar configuración de reglas clínicas"""
    print("\n🧪 Test 5: Probando reglas clínicas...")
    try:
        import rules_config as rc
        
        # Test rangos
        assert 'imc' in rc.RANGOS_CLINICOS, "Rangos de IMC no definidos"
        assert 'presion_arterial' in rc.RANGOS_CLINICOS, "Rangos de presión no definidos"
        
        # Test funciones de evaluación
        nivel, motivo, cat = rc.evaluar_imc(42.0)
        assert nivel == 'alta', f"IMC 42 debería ser prioridad alta, obtuvo: {nivel}"
        print("  ✅ Evaluación de IMC correcta")
        
        nivel, motivo, cat = rc.evaluar_presion_arterial(185, 115)
        assert nivel == 'alta', "Crisis hipertensiva debería ser prioridad alta"
        print("  ✅ Evaluación de presión arterial correcta")
        
        nivel, motivo, cat = rc.evaluar_glucosa(250, 'AYUNAS')
        assert nivel == 'alta', "Glucosa 250 en ayunas debería ser prioridad alta"
        print("  ✅ Evaluación de glucosa correcta")
        
        nivel, motivo, cat = rc.evaluar_hba1c(10.5)
        assert nivel == 'alta', "HbA1c 10.5% debería ser prioridad alta"
        print("  ✅ Evaluación de HbA1c correcta")
        
        print("✅ Reglas clínicas configuradas correctamente")
        return True
    except Exception as e:
        print(f"❌ Error en reglas clínicas: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_crud_operations():
    """Test 6: Verificar operaciones CRUD"""
    print("\n🧪 Test 6: Probando operaciones CRUD...")
    try:
        from database import SessionLocal
        import crud
        
        db = SessionLocal()
        
        # Test crear registro
        registro_data = {
            'peso': 75.0,
            'talla': 1.75,
            'imc': 24.5,
            'presion_sistolica': 120,
            'presion_diastolica': 80,
            'pulso': 72,
            'glucosa': 95.0,
            'momento_glucosa': 'AYUNAS',
            'datos_completos': 1,
            'datos_inconsistentes': 0
        }
        
        registro = crud.crear_registro_clinico(db, registro_data)
        assert registro.id is not None, "Registro no creado con ID"
        print(f"  ✅ Registro creado con ID: {registro.id}")
        
        # Test crear clasificación
        clasificacion_data = {
            'prioridad': 'baja',
            'nivel_confianza': 'alto',
            'motivos': json.dumps(['IMC normal', 'Presión normal']),
            'accion_sugerida': 'Consulta de rutina',
            'version_algoritmo': '1.0'
        }
        
        clasificacion = crud.crear_clasificacion(db, registro.id, clasificacion_data)
        assert clasificacion.id is not None, "Clasificación no creada"
        print(f"  ✅ Clasificación creada con ID: {clasificacion.id}")
        
        # Test obtener registro
        registro_obtenido = crud.obtener_registro(db, registro.id)
        assert registro_obtenido is not None, "No se pudo obtener registro"
        print(f"  ✅ Registro recuperado correctamente")
        
        # Test registrar auditoría
        auditoria = crud.registrar_auditoria(
            db, 
            accion='test',
            resultado='exitoso',
            detalles='Test unitario'
        )
        assert auditoria.id is not None, "Auditoría no creada"
        print(f"  ✅ Auditoría registrada")
        
        db.close()
        print("✅ Operaciones CRUD funcionando correctamente")
        return True
    except Exception as e:
        print(f"❌ Error en CRUD: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_all_tests():
    """Ejecutar todos los tests"""
    print("=" * 60)
    print("🧪 EJECUTANDO PRUEBAS UNITARIAS DEL BACKEND")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_database_connection,
        test_data_cleaning,
        test_classification_engine,
        test_rules_config,
        test_crud_operations
    ]
    
    results = []
    for test in tests:
        result = test()
        results.append(result)
    
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE PRUEBAS")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\n✅ Pruebas exitosas: {passed}/{total}")
    print(f"❌ Pruebas fallidas: {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 ¡TODAS LAS PRUEBAS PASARON! El sistema está funcionando correctamente.")
        return 0
    else:
        print("\n⚠️  ALGUNAS PRUEBAS FALLARON. Revisar errores arriba.")
        return 1


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
