"""
Tests para el módulo de Chatbot
"""

import pytest
from ia.chatbot import Chatbot

def test_chatbot_inicializacion():
    """Test que verifica la inicialización del chatbot"""
    chatbot = Chatbot()
    assert chatbot is not None
    assert chatbot.historial == []
    assert chatbot.sesion_activa == False

def test_procesar_mensaje():
    """Test que verifica el procesamiento de mensajes"""
    chatbot = Chatbot()
    respuesta = chatbot.procesar_mensaje("hola")
    assert "Hola" in respuesta or "hola" in respuesta.lower()

def test_historial():
    """Test que verifica el manejo del historial"""
    chatbot = Chatbot()
    chatbot.historial.append({
        "usuario": "¿Cómo estás?",
        "asistente": "Bien, gracias"
    })
    assert len(chatbot.obtener_historial()) == 1

if __name__ == "__main__":
    pytest.main([__file__])
