"""
Funciones auxiliares y utilidades
"""

from datetime import datetime
from colorama import Fore, Back, Style, init

init(autoreset=True)

def mostrar_banner():
    """
    Muestra el banner de inicio de la IA
    """
    banner = f"""
    {Fore.CYAN}╔═══════════════════════════════════════════════════════════╗
    ║                   🤖 IA AUTÓNOMA v1.0.0                  ║
    ║         Sistema Inteligente de Automatización             ║
    ║                                                           ║
    ║  ✓ Chatbot Conversacional                                ║
    ║  ✓ Web Scraper Inteligente                               ║
    ║  ✓ Asistente de Tareas                                   ║
    ║  ✓ Sistema de Automatización                             ║
    ║                                                           ║
    ║  Autor: stivenm3040                                      ║
    ║  Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M')}                                   ║
    ╚═══════════════════════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)

def formatear_tiempo(segundos):
    """
    Formatea segundos a formato legible
    """
    minutos, seg = divmod(segundos, 60)
    horas, minutos = divmod(minutos, 60)
    return f"{int(horas)}h {int(minutos)}m {int(seg)}s"

def limpiar_pantalla():
    """
    Limpia la pantalla de la terminal
    """
    import os
    os.system("cls" if os.name == "nt" else "clear")

def mostrar_progreso(actual, total):
    """
    Muestra una barra de progreso
    """
    porcentaje = (actual / total) * 100
    barra = "█" * int(porcentaje // 10) + "░" * (10 - int(porcentaje // 10))
    print(f"\rProgreso: [{barra}] {porcentaje:.0f}%", end="")
