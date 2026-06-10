# TRON1 - AI Assistant System

Un sistema asistente de IA inteligente similar a Jarvis y Hermes, construido en Python.

## 🤖 Características

- **Procesamiento de Lenguaje Natural (NLP)** - Entiende comandos en lenguaje natural
- **Sistema de Habilidades Modular** - Agrega nuevas funcionalidades fácilmente
- **Entrada por Voz y Texto** - Interactúa de múltiples formas
- **Salida por Voz** - Respuestas habladas
- **Integración con APIs** - Conecta con servicios externos
- **Automatización del Hogar** - Control de dispositivos IoT
- **GUI de Escritorio** - Interfaz visual moderna con PyQt5
- **Extensible** - Arquitectura modular para agregar skills personalizados

## 🏗️ Estructura del Proyecto

```
tron1/
├── src/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── nlu.py              # Procesamiento de lenguaje natural
│   │   ├── intent_handler.py   # Manejo de intenciones
│   │   └── skill_manager.py    # Gestor de habilidades
│   ├── skills/
│   │   ├── __init__.py
│   │   ├── base_skill.py       # Clase base para habilidades
│   │   ├── weather.py
│   │   ├── system_info.py
│   │   ├── calendar.py
│   │   └── smart_home.py
│   ├── input/
│   │   ├── __init__.py
│   │   ├── voice_input.py
│   │   └── text_input.py
│   ├── output/
│   │   ├── __init__.py
│   │   ├── voice_output.py
│   │   └── text_output.py
│   ├── gui/
│   │   ├── __init__.py
│   │   ├── main_window.py      # Ventana principal
│   │   ├── widgets.py          # Widgets personalizados
│   │   ├── styles.py           # Estilos CSS
│   │   └── utils.py            # Utilidades GUI
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   └── main.py                 # Punto de entrada principal
├── config/
│   └── config.yaml             # Configuración general
├── tests/
│   ├── __init__.py
│   ├── test_nlu.py
│   └── test_skills.py
├── requirements.txt
├── .gitignore
└── setup.py
```

## 📋 Requisitos

- Python 3.9+
- pip (gestor de paquetes)

## 🚀 Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/EstrellaMarina-a11y/tron1.git
cd tron1
```

2. Crea un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecuta la GUI:
```bash
python src/main.py
```

## 💡 Uso Básico

### Interfaz Gráfica
```bash
python src/main.py
```

La GUI te permitirá:
- 💬 Escribir comandos en la barra de entrada
- 🎤 Usar entrada de voz
- 📊 Ver respuestas formateadas
- ⚙️ Ajustar configuraciones

### Uso Programático
```python
from src.core.skill_manager import SkillManager
from src.core.nlu import NLU

# Inicializar el sistema
nlu = NLU()
skill_manager = SkillManager()

# Procesar un comando
user_input = "¿Cuál es el clima en Madrid?"
intent, entities = nlu.process(user_input)
response = skill_manager.execute(intent, entities)
print(response)
```

## 📚 Documentación

Ver la carpeta `/docs` para documentación detallada sobre:
- Crear nuevas habilidades
- Configurar el NLP
- Integración con APIs
- Desarrollo avanzado
- Personalización de la GUI

## 🔧 Configuración

Edita `config/config.yaml` para personalizar:
- Idioma del asistente
- Nombres de activación
- APIs externas
- Dispositivos IoT
- Tema de la GUI

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature')`
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE`.

## 📧 Contacto

**Autor**: EstrellaMarina-a11y

---

**¡Ayúdame a convertir a TRON1 en el mejor asistente de IA!** 🚀
