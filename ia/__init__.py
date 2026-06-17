"""
IA Autónoma - Sistema de Inteligencia Artificial Avanzado
Versión: 1.0.0
"""

from .core import IAAutonoma
from .chatbot import Chatbot
from .scraper import WebScraper
from .tareas import AsistenteTareas
from .automatizacion import SistemaAutomatizacion

__version__ = "1.0.0"
__author__ = "stivenm3040"
__all__ = [
    "IAAutonoma",
    "Chatbot",
    "WebScraper",
    "AsistenteTareas",
    "SistemaAutomatizacion"
]
