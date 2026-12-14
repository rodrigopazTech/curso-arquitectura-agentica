# ==============================================================================
# CLASE 1: ¿Qué es una API de IA y qué es un Agent Harness?
# Referencia oficial: LangChain Academy (`lca-deepagents`)
#   - Module 1, Lesson 1: Deep Agents Overview
#
# Objetivo:
#   Desmitificar qué es una API de IA, cómo proteger tu API Key en `.env`,
#   cómo enviar tu primera petición a Google Gemini con `init_chat_model` y
#   cómo extraer el texto limpio de la respuesta con `.text` (LangChain 1.x).
# ==============================================================================

import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# ==============================================================================
# 1. CARGAR LA LLAVE SECRETA (API KEY) DESDE `.env`
# ==============================================================================
# QUÉ:   Cargamos `GOOGLE_API_KEY` desde el archivo `.env` a la memoria del script.
# CÓMO:  Ejecutando `load_dotenv()` y validando que la variable exista con `os.getenv`.
# POR QUÉ:
#   - Una API necesita identificarte y validar tus permisos mediante una llave secreta.
#   - Nunca debes pegar tu API Key directo en el archivo `.py`: si subes el código
#     a GitHub, cualquiera podría robarla y gastar tu cuota.
#   - `.env` está en `.gitignore`, por lo que vive solo en tu computadora.
load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("No se encontró GOOGLE_API_KEY. Revisa tu archivo .env en la raíz.")


# ==============================================================================
# 2. INICIALIZAR EL MODELO (NIVEL 1: LLAMADA DIRECTA A LA API DE GEMINI)
# ==============================================================================
# QUÉ:   Creamos el objeto `modelo` que representa nuestra conexión con Gemini.
# CÓMO:  Llamando a `init_chat_model("google_genai:gemini-3.5-flash", ...)`.
# POR QUÉ:
#   - En esta Clase 1 hacemos una llamada DIRECTA al modelo (Nivel 1: Prompt -> Respuesta),
#     sin agente ni herramientas todavía, para entender la base antes de dar el salto
#     al Agent Harness (`create_deep_agent`) en la Clase 2.
#   - Usar `init_chat_model` (de LangChain) en vez del SDK crudo te da una interfaz
#     estándar: mañana puedes cambiar de Gemini a Anthropic u OpenAI sin reescribir tu código.
modelo = init_chat_model(
    "google_genai:gemini-3.5-flash",
    timeout=60,
    max_retries=2,
)


# ==============================================================================
# 3. ENVIAR EL PROMPT Y RECIBIR EL OBJETO DE RESPUESTA (`AIMessage`)
# ==============================================================================
# QUÉ:   Enviamos una pregunta de texto a los servidores de Google y guardamos la respuesta.
# CÓMO:  Llamando a `modelo.invoke(pregunta)`.
# POR QUÉ:
#   - Por debajo, `invoke()` empaqueta tu texto en una petición HTTP/JSON, la manda
#     por internet a la API de Google usando tu `GOOGLE_API_KEY`, espera la respuesta
#     del modelo y la convierte en un objeto `AIMessage` de Python con metadatos
#     (tokens usados, id, contenido, etc.).
pregunta = (
    "Explícame en 3 líneas sencillas qué es un agente de inteligencia artificial "
    "y da 1 ejemplo de la vida diaria."
)

print("Enviando pregunta a Gemini...")
respuesta = modelo.invoke(pregunta)


# ==============================================================================
# 4. EXTRAER EL TEXTO LIMPIO (`respuesta.text`)
# ==============================================================================
# QUÉ:   Imprimimos únicamente el texto legible generado por Gemini.
# CÓMO:  Accediendo a la propiedad `respuesta.text`.
# POR QUÉ:
#   - Si imprimes `respuesta` completo, verás todo el objeto `AIMessage` con metadatos.
#   - En LangChain 1.x + `langchain-google-genai>=4.x`, `respuesta.content` puede
#     devolver una lista de bloques estructurados en lugar de un string simple.
#   - `respuesta.text` es la forma oficial y limpia de obtener siempre texto plano.
print(f"\nTipo de objeto devuelto: {type(respuesta).__name__}")
print("\n--- RESPUESTA LIMPIA (respuesta.text) ---")
print(respuesta.text)
