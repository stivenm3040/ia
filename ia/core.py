"""
Módulo central de la IA Autónoma
Orquesta todos los componentes del sistema
"""

import os
from datetime import datetime
from loguru import logger

from .chatbot import Chatbot
from .scraper import WebScraper
from .tareas import AsistenteTareas
from .automatizacion import SistemaAutomatizacion
from .config import Config

class IAAutonoma:
    """
    Sistema principal de IA Autónoma que orquesta:
    - Chatbot conversacional
    - Web scraping inteligente
    - Asistente de tareas
    - Sistema de automatización
    """
    
    def __init__(self):
        """Inicializa la IA Autónoma con todos sus módulos"""
        logger.info("🔧 Inicializando IA Autónoma...")
        
        self.config = Config()
        self.chatbot = Chatbot()
        self.scraper = WebScraper()
        self.tareas = AsistenteTareas()
        self.automatizacion = SistemaAutomatizacion()
        
        self.activo = True
        self.inicio = datetime.now()
        
        logger.info("✅ IA Autónoma inicializada correctamente")
    
    def iniciar_chatbot(self):
        """Inicia el módulo de chatbot conversacional"""
        logger.info("💬 Iniciando Chatbot Conversacional...")
        self.chatbot.iniciar_sesion()
    
    def iniciar_scraper(self):
        """Inicia el módulo de web scraping"""
        logger.info("🔍 Iniciando Web Scraper...")
        query = input("\n🔍 ¿Qué deseas buscar? ")
        resultados = self.scraper.buscar(query)
        self.scraper.mostrar_resultados(resultados)
    
    def iniciar_asistente_tareas(self):
        """Inicia el módulo de asistente de tareas"""
        logger.info("⚙️ Iniciando Asistente de Tareas...")
        self.tareas.mostrar_menu()
    
    def iniciar_automatizacion(self):
        """Inicia el sistema de automatización"""
        logger.info("🤖 Iniciando Sistema de Automatización...")
        self.automatizacion.mostrar_menu()
    
    def mostrar_estado(self):
        """Muestra el estado actual del sistema"""
        tiempo_ejecucion = datetime.now() - self.inicio
        print("\n" + "="*60)
        print("📊 ESTADO DEL SISTEMA")
        print("="*60)
        print(f"✅ Estado: {'Activo' if self.activo else 'Inactivo'}")
        print(f"⏱️  Tiempo de ejecución: {tiempo_ejecucion}")
        print(f"🤖 Módulos disponibles: 4")
        print(f"  - Chatbot: {'✓' if self.chatbot else '✗'}")
        print(f"  - Web Scraper: {'✓' if self.scraper else '✗'}")
        print(f"  - Asistente de Tareas: {'✓' if self.tareas else '✗'}")
        print(f"  - Automatización: {'✓' if self.automatizacion else '✗'}")
        print("="*60)
    
    def mostrar_configuracion(self):
        """Muestra y permite editar la configuración"""
        print("\n" + "="*60)
        print("⚙️  CONFIGURACIÓN DEL SISTEMA")
        print("="*60)
        print(f"Modelo de Chatbot: {self.config.get('MODELO_CHATBOT', 'N/A')}")
        print(f"Nivel de Logging: {self.config.get('LOG_LEVEL', 'N/A')}")
        print(f"Auto-ejecutar: {self.config.get('AUTO_EJECUTAR', 'N/A')}")
        print(f"Intervalo de verificación: {self.config.get('INTERVALO_VERIFICACION', 'N/A')}s")
        print("="*60)
    
    def detener(self):
        """Detiene todos los módulos de la IA"""
        logger.info("🛑 Deteniendo IA Autónoma...")
        self.activo = False
        logger.info("✅ IA Autónoma detenida")
