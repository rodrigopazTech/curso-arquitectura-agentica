# ==============================================================================
# CLASE 1: Mi primera llamada a la API de Google Gemini con Python
# Objetivo: Entender cómo se conecta un programa en Python con un modelo de IA
#           sin usar el navegador web, cargando nuestra llave secreta de forma segura.
# ==============================================================================

# 1. IMPORTACIONES (Traer herramientas que otras personas ya programaron)
# "import" sirve para cargar librerías o módulos en nuestro archivo.

import os  # "os" es una librería que ya viene incluida en Python. Nos permite hablar con el sistema operativo (Windows/Mac) para leer variables ocultas.

# "from X import Y" significa: de la librería X, tráeme solo la herramienta específica Y.
from dotenv import load_dotenv  # "load_dotenv" busca un archivo llamado ".env" y carga las contraseñas secretas que guardamos ahí.
from langchain.chat_models import init_chat_model  # "init_chat_model" es la función oficial de LangChain para encender cualquier modelo de IA (Gemini, OpenAI, etc.).


# 2. CARGAR LA LLAVE SECRETA (API KEY)
# Ejecutamos la función load_dotenv() con paréntesis () porque le estamos dando la orden de correr ahora mismo.
# Esto lee el archivo ".env" y guarda GOOGLE_API_KEY en la memoria temporal de este programa.
load_dotenv()

# (Opcional de verificación) Podemos comprobar que la llave existe sin imprimirla en pantalla.
# "if not ..." significa "si NO existe...".
if not os.getenv("GOOGLE_API_KEY"):
    # "raise ValueError(...)" detiene el programa con un mensaje claro si olvidaste crear el .env.
    raise ValueError("No se encontró GOOGLE_API_KEY. Revisa tu archivo .env")


# 3. INICIALIZAR EL MODELO (Encender el "cerebro" de Gemini)
# Creamos una variable llamada "modelo" (una caja con nombre donde guardamos la conexión a Gemini).
# El signo "=" NO significa igualdad matemática; en Python significa "guarda lo de la derecha dentro de la caja de la izquierda".
modelo = init_chat_model(
    model="gemini-3.5-flash",      # Parámetro 1: El nombre exacto del modelo de Google que queremos usar (Flash es rápido y económico).
    model_provider="google_genai", # Parámetro 2: Le decimos a LangChain que el proveedor es Google Gemini.
    temperature=0.7                # Parámetro 3: Qué tan creativo es (0.0 = muy serio y repetitivo, 1.0 = muy creativo).
)


# 4. PREPARAR LA PREGUNTA (El "Prompt")
# Guardamos nuestro texto entre comillas ("...") dentro de una variable llamada "pregunta".
# En programación, a los textos entre comillas se les llama "strings" (cadenas de texto).
pregunta = "Explícame en 3 líneas sencillas qué es un agente de inteligencia artificial y da 1 ejemplo de la vida diaria."


# 5. ENVIAR LA PETICIÓN A LA API Y RECIBIR LA RESPUESTA
print("Enviando pregunta a Gemini...")  # "print()" muestra un mensaje en la terminal para saber que el programa está trabajando.

# "modelo.invoke(pregunta)" es el momento mágico:
# Tu computadora empaqueta la pregunta, la manda por internet a los servidores de Google usando tu API Key,
# espera a que Gemini piense, y guarda TODO el paquete de respuesta en la variable "respuesta".
respuesta = modelo.invoke(pregunta)


# 6. MOSTRAR EL RESULTADO EN PANTALLA
print("\n--- RESPUESTA COMPLETA (OBJETO) ---")
# Si imprimimos "respuesta" tal cual, veremos que no es solo texto, sino un objeto (AIMessage) con metadatos (tokens, id, etc.).
#print(respuesta)

print("\n--- RESPUESTA LIMPIA (SOLO TEXTO) ---")
# El punto "." sirve para entrar dentro de un objeto y sacar una pieza específica.
# "respuesta.content" extrae únicamente el texto legible que escribió Gemini para nosotros.
print(respuesta.text)
#print(respuesta["messages"][-1].text)
