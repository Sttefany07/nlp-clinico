"""
Motor de Clasificación Clínica Inicial
Sistema de priorización basado en reglas clínicas
"""
from typing import Dict, List, Optional
import rules_config as rc

class ClassificationEngine:
    """
    Motor de clasificación clínica basado en reglas configurables
    """
    
    def __init__(self):
        self.version = "1.0"
        self.disclaimer = rc.MENSAJES_SISTEMA["disclaimer"]
    
    def clasificar_paciente(self, registro: Dict) -> Dict:
        """
        Clasificar un paciente según sus datos clínicos
        
        Args:
            registro: Diccionario con datos clínicos del paciente
            
        Returns:
            Diccionario con resultado de clasificación
        """
        # Extraer datos
        imc = registro.get("imc")
        pabd = registro.get("perimetro_abdominal")
        sistolica = registro.get("presion_sistolica")
        diastolica = registro.get("presion_diastolica")
        pulso = registro.get("pulso")
        glucosa = registro.get("glucosa")
        momento = registro.get("momento_glucosa")
        hba1c = registro.get("hba1c")
        colesterol = registro.get("colesterol_total")
        
        # Evaluar cada variable
        evaluaciones = []
        alertas_altas = 0
        alertas_medias = 0
        datos_faltantes = 0
        
        # Evaluar IMC
        nivel, motivo, categoria = rc.evaluar_imc(imc)
        if nivel:
            evaluaciones.append({
                "variable": "IMC",
                "nivel": nivel,
                "motivo": motivo,
                "valor": imc
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Evaluar perímetro abdominal
        nivel, motivo, categoria = rc.evaluar_perimetro_abdominal(pabd)
        if nivel:
            evaluaciones.append({
                "variable": "Perímetro Abdominal",
                "nivel": nivel,
                "motivo": motivo,
                "valor": pabd
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Evaluar presión arterial
        nivel, motivo, categoria = rc.evaluar_presion_arterial(sistolica, diastolica)
        if nivel:
            evaluaciones.append({
                "variable": "Presión Arterial",
                "nivel": nivel,
                "motivo": motivo,
                "valor": f"{sistolica}/{diastolica}"
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Evaluar pulso
        nivel, motivo, categoria = rc.evaluar_pulso(pulso)
        if nivel:
            evaluaciones.append({
                "variable": "Pulso",
                "nivel": nivel,
                "motivo": motivo,
                "valor": pulso
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Evaluar glucosa
        nivel, motivo, categoria = rc.evaluar_glucosa(glucosa, momento)
        if nivel:
            evaluaciones.append({
                "variable": "Glucosa",
                "nivel": nivel,
                "motivo": motivo,
                "valor": glucosa,
                "contexto": momento or "No especificado"
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Evaluar HbA1c
        nivel, motivo, categoria = rc.evaluar_hba1c(hba1c)
        if nivel:
            evaluaciones.append({
                "variable": "HbA1c",
                "nivel": nivel,
                "motivo": motivo,
                "valor": hba1c
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Evaluar colesterol
        nivel, motivo, categoria = rc.evaluar_colesterol(colesterol)
        if nivel:
            evaluaciones.append({
                "variable": "Colesterol Total",
                "nivel": nivel,
                "motivo": motivo,
                "valor": colesterol
            })
            if nivel == "alta":
                alertas_altas += 1
            elif nivel == "media":
                alertas_medias += 1
        else:
            datos_faltantes += 1
        
        # Determinar prioridad final
        prioridad = self._determinar_prioridad(
            alertas_altas, 
            alertas_medias, 
            datos_faltantes,
            len(evaluaciones)
        )
        
        # Determinar nivel de confianza
        nivel_confianza = self._determinar_confianza(datos_faltantes, len(evaluaciones))
        
        # Generar motivos y acción sugerida
        motivos = [eval["motivo"] for eval in evaluaciones if eval["nivel"] != "baja"]
        accion_sugerida = self._generar_accion_sugerida(prioridad, evaluaciones)
        
        # Resultado
        resultado = {
            "prioridad": prioridad,
            "nivel_confianza": nivel_confianza,
            "motivos": motivos,
            "accion_sugerida": accion_sugerida,
            "evaluaciones_detalladas": evaluaciones,
            "estadisticas": {
                "alertas_altas": alertas_altas,
                "alertas_medias": alertas_medias,
                "datos_faltantes": datos_faltantes,
                "datos_evaluados": len(evaluaciones)
            },
            "version_algoritmo": self.version,
            "disclaimer": self.disclaimer
        }
        
        return resultado
    
    def _determinar_prioridad(self, alertas_altas: int, alertas_medias: int, 
                             datos_faltantes: int, datos_evaluados: int) -> str:
        """
        Determinar prioridad final basándose en alertas
        """
        # Si hay 2 o más alertas altas -> PRIORIDAD ALTA
        if alertas_altas >= 2:
            return "alta"
        
        # Si hay 1 alerta alta -> PRIORIDAD ALTA
        if alertas_altas >= 1:
            return "alta"
        
        # Si hay 3 o más alertas medias -> PRIORIDAD MEDIA
        if alertas_medias >= 3:
            return "media"
        
        # Si hay 1-2 alertas medias -> PRIORIDAD MEDIA
        if alertas_medias >= 1:
            return "media"
        
        # Si todos los valores evaluados están normales -> PRIORIDAD BAJA
        return "baja"
    
    def _determinar_confianza(self, datos_faltantes: int, datos_evaluados: int) -> str:
        """
        Determinar nivel de confianza según datos disponibles
        """
        total_variables = datos_faltantes + datos_evaluados
        
        if total_variables == 0:
            return "bajo"
        
        porcentaje_disponible = (datos_evaluados / total_variables) * 100
        
        if porcentaje_disponible >= 80:
            return "alto"
        elif porcentaje_disponible >= 50:
            return "medio"
        else:
            return "bajo"
    
    def _generar_accion_sugerida(self, prioridad: str, evaluaciones: List[Dict]) -> str:
        """
        Generar acción sugerida según prioridad y evaluaciones
        """
        acciones = {
            "alta": "Atención prioritaria. Evaluación médica urgente recomendada.",
            "media": "Programar consulta médica. Seguimiento clínico recomendado.",
            "baja": "Consulta médica de rutina. Continuar monitoreo regular."
        }
        
        accion_base = acciones.get(prioridad, "Evaluación médica recomendada.")
        
        # Agregar recomendaciones específicas si hay alertas críticas
        alertas_criticas = [e for e in evaluaciones if e["nivel"] == "alta"]
        
        if alertas_criticas:
            variables_criticas = [e["variable"] for e in alertas_criticas]
            accion_base += f" Atención especial a: {', '.join(variables_criticas)}."
        
        return accion_base


# Instancia global del motor
motor_clasificacion = ClassificationEngine()


def clasificar_registro(registro: Dict) -> Dict:
    """
    Función helper para clasificar un registro
    """
    return motor_clasificacion.clasificar_paciente(registro)
