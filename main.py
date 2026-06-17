#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Punto de entrada principal de la IA Autónoma
Autor: stivenm3040
Versión: 1.0.0
"""

import sys
import os
from pathlib import Path
from loguru import logger
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Agregar el directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

from ia import IAAutonoma
from ia.utils import mostrar_banner

# Configurar logging
logger.remove()
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level=os.getenv("LOG_LEVEL", "INFO")
)
logger.add(
    "logs/ia.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
    level="DEBUG",
    rotation="500 MB"
)

def main():
    """
    Función principal que inicia la IA Autónoma
    """
    try:
        # Mostrar banner
        mostrar_banner()
        
        logger.info("🚀 Iniciando IA Autónoma...")
        
        # Inicializar la IA
        ia = IAAutonoma()
        
        logger.info("✅ IA Autónoma inicializada exitosamente")
        logger.info("📝 Modo interactivo. Escribe 'ayuda' para ver comandos disponibles")
        
        # Mostrar menú principal
        mostrar_menu_principal(ia)
        
    except KeyboardInterrupt:
        logger.info("\n⚠️ Programa interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        logger.error(f"❌ Error fatal: {str(e)}", exc_info=True)
        sys.exit(1)

def mostrar_menu_principal(ia):
    """
    Menú interactivo principal
    """
    while True:
        print("\n" + "="*60)
        print("📋 MENÚ PRINCIPAL")
        print("="*60)
        print("1. 💬 Chatbot Conversacional")
        print("2. 🔍 Web Scraper Inteligente")
        print("3. ⚙️  Asistente de Tareas")
        print("4. 🤖 Sistema de Automatización")
        print("5. 📊 Ver Estado del Sistema")
        print("6. ⚙️  Configuración")
        print("7. 🚪 Salir")
        print("="*60)
        
        opcion = input("\n👉 Selecciona una opción (1-7): ").strip()
        
        if opcion == "1":
            ia.iniciar_chatbot()
        elif opcion == "2":
            ia.iniciar_scraper()
        elif opcion == "3":
            ia.iniciar_asistente_tareas()
        elif opcion == "4":
            ia.iniciar_automatizacion()
        elif opcion == "5":
            ia.mostrar_estado()
        elif opcion == "6":
            ia.mostrar_configuracion()
        elif opcion == "7":
            logger.info("👋 Hasta luego!")
            break
        else:
            print("❌ Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
