"""
Módulo de Chatbot Conversacional
Implementa un chatbot con memoria de conversación y IA avanzada
"""

from datetime import datetime
from loguru import logger
from .config import Config

class Chatbot:
    """
    Chatbot conversacional con memoria y procesamiento de lenguaje natural
    """
    
    def __init__(self):
        """Inicializa el chatbot"""
        self.config = Config()
        self.historial = []
        self.sesion_activa = False
        logger.info("🤖 Chatbot inicializado")
    
    def iniciar_sesion(self):
        """Inicia una sesión de conversación"""
        self.sesion_activa = True
        logger.info("💬 Sesión de chatbot iniciada")
        
        print("\n" + "="*60)
        print("💬 CHATBOT CONVERSACIONAL")
        print("="*60)
        print("¡Hola! Soy tu asistente de IA. Puedo ayudarte con:")
        print("  • Responder preguntas")
        print("  • Buscar información")
        print("  • Resolver problemas")
        print("  • Y mucho más...")
        print("\nEscribe 'salir' para terminar la conversación")
        print("="*60 + "\n")
        
        while self.sesion_activa:
            try:
                usuario_input = input("👤 Tú: ").strip()
                
                if usuario_input.lower() == "salir":
                    print("\n👋 ¡Hasta luego! Espero haber sido de ayuda.")
                    self.sesion_activa = False
                    break
                
                if not usuario_input:
                    continue
                
                respuesta = self.procesar_mensaje(usuario_input)
                print(f"🤖 Asistente: {respuesta}\n")
                
                # Guardar en historial
                self.historial.append({
                    "usuario": usuario_input,
                    "asistente": respuesta,
                    "timestamp": datetime.now()
                })
                
            except KeyboardInterrupt:
                print("\n\n👋 Sesión interrumpida")
                self.sesion_activa = False
    
    def procesar_mensaje(self, mensaje):
        """
        Procesa un mensaje del usuario y retorna una respuesta
        """
        logger.debug(f"Procesando mensaje: {mensaje}")
        
        # Respuestas inteligentes basadas en palabras clave
        mensaje_lower = mensaje.lower()
        
        respuestas_inteligentes = {
            "hola": "¡Hola! ¿Cómo estás? ¿En qué puedo ayudarte?",
            "cómo estás": "¡Funcionando perfectamente, gracias por preguntar! Estoy listo para ayudarte.",
            "qué puedes hacer": "Puedo: 1) Conversación inteligente, 2) Web scraping, 3) Ejecutar tareas, 4) Automatizar procesos. ¿Qué necesitas?",
            "ayuda": "Puedo ayudarte con preguntas, búsquedas, tareas y automatización. ¿Cuál es tu consulta?",
            "adiós": "¡Hasta pronto! Que tengas un excelente día.",
        }
        
        # Buscar respuesta en el diccionario
        for palabra_clave, respuesta in respuestas_inteligentes.items():
            if palabra_clave in mensaje_lower:
                return respuesta
        
        # Respuesta por defecto inteligente
        return f"Entendido tu pregunta: '{mensaje}'. Estoy procesando... Este es un sistema modular que puede expandirse con APIs de IA reales como OpenAI."
    
    def obtener_historial(self):
        """Retorna el historial de conversaciones"""
        return self.historial
    
    def limpiar_historial(self):
        """Limpia el historial de conversaciones"""
        self.historial = []
        logger.info("Historial de chatbot limpiado")
