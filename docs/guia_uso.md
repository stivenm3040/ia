# 📖 Guía de Uso - IA Autónoma

## Tabla de Contenidos

1. [Introducción](#introducción)
2. [Instalación](#instalación)
3. [Uso Básico](#uso-básico)
4. [Módulos](#módulos)
5. [Ejemplos Avanzados](#ejemplos-avanzados)
6. [Troubleshooting](#troubleshooting)

## Introducción

LA IA Autónoma es un sistema completo que integra:
- **Chatbot**: Conversación inteligente
- **Web Scraper**: Búsqueda y extracción de datos
- **Asistente de Tareas**: Gestión de actividades
- **Automatización**: Flujos de trabajo automáticos

## Instalación

### Requisitos
- Python 3.9+
- pip
- Git

### Pasos

```bash
# Clonar repositorio
git clone https://github.com/stivenm3040/ia.git
cd ia

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python main.py
```

## Uso Básico

### Iniciar la IA

```bash
python main.py
```

Verás un menú interactivo:

```
1. 💬 Chatbot Conversacional
2. 🔍 Web Scraper Inteligente
3. ⚙️  Asistente de Tareas
4. 🤖 Sistema de Automatización
5. 📊 Ver Estado del Sistema
6. ⚙️  Configuración
7. 🚪 Salir
```

## Módulos

### 1. Chatbot Conversacional

Conversa de forma natural:

```
👤 Tú: ¿Cómo estás?
🤖 Asistente: ¡Funcionando perfectamente, gracias por preguntar!
```

**Comandos especiales:**
- `salir`: Terminar la conversación

### 2. Web Scraper

Busca información en internet:

```
🔍 ¿Qué deseas buscar? Python programación
📌 Resultado 1:
   Título: Resultado sobre Python
   URL: https://ejemplo.com
   Descripción: ...
```

### 3. Asistente de Tareas

Gestiona tus tareas:

```
1. ➕ Crear nueva tarea
2. 📋 Ver tareas pendientes
3. ✅ Marcar tarea como completada
...
```

**Ejemplo:**
```
Título: Aprender Python
Descripción: Completar curso online
Prioridad: alta
```

### 4. Sistema de Automatización

Automatiza procesos:

```
1. ➕ Crear nuevo flujo de automatización
2. 📋 Ver flujos existentes
3. ▶️  Ejecutar flujo
```

## Ejemplos Avanzados

### Usar en Scripts

```python
from ia import IAAutonoma, Chatbot, WebScraper

# Inicializar
ia = IAAutonoma()

# Chatbot
chatbot = Chatbot()
respuesta = chatbot.procesar_mensaje("Hola")
print(respuesta)

# Web Scraper
scraper = WebScraper()
resultados = scraper.buscar("Python", cantidad=5)
for r in resultados:
    print(f"- {r['titulo']}: {r['url']}")
```

### Automatizar Tareas

```python
from ia.tareas import AsistenteTareas

tareas = AsistenteTareas()

# Crear tarea
tarea = {
    "titulo": "Enviar reporte",
    "descripcion": "Enviar reporte semanal",
    "prioridad": "alta"
}

tareas.tareas.append(tarea)
print("Tarea creada")
```

## Troubleshooting

### Problema: "ModuleNotFoundError"

**Solución:**
```bash
pip install -r requirements.txt
```

### Problema: "API Key no configurada"

**Solución:**
Edita `.env` y agrega tus claves:
```env
OPENAI_API_KEY=tu_clave
GOOGLE_API_KEY=tu_clave
```

### Problema: "Conexión a internet fallida"

**Solución:**
- Verifica tu conexión
- Comprueba los tiempos de espera en `.env`
- El sistema usa valores mock si falla

## Soporte

Para más ayuda:
- 📧 Email: stivenm3040@gmail.com
- 🐙 GitHub: https://github.com/stivenm3040/ia
- 📖 Wiki: Próximamente

---

**¡Disfruta automatizando con IA! 🚀**
