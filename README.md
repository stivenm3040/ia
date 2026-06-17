# 🤖 IA Autónoma Inteligente

Sistema de inteligencia artificial avanzado con conexión a internet, chatbot conversacional, web scraper inteligente y asistente de automatización.

## 🚀 Características

### 1. **Chatbot Conversacional**
- Conversación natural con contexto
- Respuestas inteligentes basadas en IA
- Memoria de conversaciones
- Procesamiento de lenguaje natural (NLP)

### 2. **Web Scraper Inteligente**
- Extrae información de sitios web
- Análisis automático de contenido
- Búsqueda inteligente en internet
- Filtrado y procesamiento de datos

### 3. **Asistente de Tareas**
- Ejecución automática de tareas
- Programación de actividades
- Notificaciones en tiempo real
- Generación de reportes

### 4. **Sistema de Automatización**
- Flujos de trabajo automáticos
- Integración con APIs externas
- Manejo de errores robusto
- Logging y monitoreo

## 📋 Instalación

### Requisitos
- Python 3.9+
- pip (gestor de paquetes)

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/stivenm3040/ia.git
cd ia

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\\Scripts\\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
cp .env.example .env
# Edita .env con tus credenciales

# 5. Ejecutar la IA
python main.py
```

## 🎯 Uso

### Iniciar el Chatbot
```python
from ia import IAAutonoma

ia = IAAutonoma()
ia.iniciar_chat()
```

### Web Scraping
```python
from ia.scraper import WebScraper

scraper = WebScraper()
resultados = scraper.buscar("Python programación")
print(resultados)
```

### Ejecutar Tareas
```python
from ia.tareas import AsistenteTareas

asistente = AsistenteTareas()
asistente.ejecutar_tarea("Enviar email", destinatario="usuario@email.com")
```

## 📁 Estructura del Proyecto

```
ia/
├── main.py                 # Punto de entrada principal
├── requirements.txt        # Dependencias del proyecto
├── .env.example           # Variables de entorno (ejemplo)
├── ia/
│   ├── __init__.py
│   ├── core.py            # Motor principal de IA
│   ├── chatbot.py         # Módulo de conversación
│   ├── scraper.py         # Web scraper inteligente
│   ├── tareas.py          # Gestor de tareas
│   ├── automatizacion.py  # Sistema de automatización
│   ├── utils.py           # Funciones auxiliares
│   └── config.py          # Configuración
├── tests/
│   ├── test_chatbot.py
│   ├── test_scraper.py
│   └── test_tareas.py
└── docs/
    └── guia_uso.md        # Documentación completa
```

## 🔧 Configuración

Edita el archivo `.env`:

```env
# APIs
OPENAI_API_KEY=tu_clave_aqui
SERPAPI_KEY=tu_clave_aqui

# Base de datos
DB_URL=sqlite:///ia.db

# Logging
LOG_LEVEL=INFO

# Automatización
AUTO_EJECUTAR=True
INTERVALO_VERIFICACION=300  # segundos
```

## 📚 Documentación Completa

Ver [docs/guia_uso.md](docs/guia_uso.md) para:
- Ejemplos avanzados
- Integración con APIs
- Personalización
- Troubleshooting

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Commit: `git commit -m 'Agrega nueva funcionalidad'`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Abre un Pull Request

## 📝 Licencia

MIT License - Ver [LICENSE](LICENSE) para detalles

## 📧 Contacto

Autor: stivenm3040
Email: stivenm3040@gmail.com

---

**¡Hecho con ❤️ para la automatización inteligente!**
