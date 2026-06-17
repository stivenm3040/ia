"""
Módulo de configuración
Maneja todas las variables de entorno y configuración
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """
    Gestiona la configuración de la IA desde variables de entorno
    """
    
    # APIs
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    GOOGLE_SEARCH_ENGINE_ID = os.getenv("GOOGLE_SEARCH_ENGINE_ID", "")
    SERPAPI_KEY = os.getenv("SERPAPI_KEY", "")
    
    # Base de datos
    DB_URL = os.getenv("DB_URL", "sqlite:///ia.db")
    DB_ECHO = os.getenv("DB_ECHO", "False").lower() == "true"
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "logs/ia.log")
    
    # Automatización
    AUTO_EJECUTAR = os.getenv("AUTO_EJECUTAR", "True").lower() == "true"
    INTERVALO_VERIFICACION = int(os.getenv("INTERVALO_VERIFICACION", "300"))
    MAX_REINTENTOS = int(os.getenv("MAX_REINTENTOS", "3"))
    TIEMPO_ESPERA_REINTENTOS = int(os.getenv("TIEMPO_ESPERA_REINTENTOS", "5"))
    
    # Web Scraping
    USER_AGENT = os.getenv("USER_AGENT", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    TIMEOUT_SCRAPER = int(os.getenv("TIMEOUT_SCRAPER", "10"))
    MAX_WORKERS_SCRAPER = int(os.getenv("MAX_WORKERS_SCRAPER", "5"))
    
    # Chatbot
    MODELO_CHATBOT = os.getenv("MODELO_CHATBOT", "gpt-3.5-turbo")
    TEMPERATURA = float(os.getenv("TEMPERATURA", "0.7"))
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2000"))
    CONTEXTO_MEMORIA = int(os.getenv("CONTEXTO_MEMORIA", "10"))
    
    # Modo desarrollo
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    VERBOSE = os.getenv("VERBOSE", "False").lower() == "true"
    
    @staticmethod
    def get(key, default=None):
        """Obtiene una configuración por clave"""
        return getattr(Config, key, default)
