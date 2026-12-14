# Clase 01: ¿Qué es una API de IA y qué es un Agent Harness?

**Módulo:** Módulo 1 — Building a Deep Agent  
**Referencia oficial:** LangChain Academy (`lca-deepagents`) — *Module 1, Lesson 1: Deep Agents Overview*

## Objetivo
Desmitificar cómo se conecta Python con un modelo de IA mediante una API usando `.env` y `init_chat_model`, y comprender la diferencia entre **3 niveles**: llamada simple a una API, Framework (LangChain/LangGraph) y *Agent Harness* (Deep Agents).

## Diagrama conceptual
*(Abre `diagrama.excalidraw` en Excalidraw para verlo interactivo, o expórtalo como `diagrama.png` al terminar la clase.)*

![Diagrama de la Clase 1](./diagrama.png)

## Conceptos clave
- **API de IA:** un puente por internet que recibe tu texto (*prompt*) autenticado con una llave secreta (`GOOGLE_API_KEY`) y te devuelve una respuesta estructurada (`AIMessage`).
- **Archivo `.env`:** guarda tus credenciales fuera del código fuente y está listado en `.gitignore` para nunca subir llaves a GitHub.
- **Los 3 niveles de abstracción:**
  1. **API simple (`init_chat_model`):** 1 prompt → 1 respuesta (sin memoria ni herramientas).
  2. **Framework (LangChain / LangGraph):** piezas de LEGO para armar tus propios flujos, nodos y grafos a medida.
  3. **Agent Harness (Deep Agents):** una "caja de herramientas lista para usar" que ya incluye bucle de decisión, planificación, sistema de archivos y subagentes.
- **Lectura limpia en LangChain 1.x:** usa `respuesta.text` (en lugar de `respuesta.content`) para obtener siempre texto plano con Gemini.

## Cómo ejecutar el código
Asegúrate de tener tu `.env` configurado con `GOOGLE_API_KEY` y las dependencias sincronizadas con `uv`:

```bash
uv sync
uv run python clases/modulo-01-building-a-deep-agent/01-api-ia-y-agent-harness/hola_gemini.py
```

## Tarea
1. Modifica `hola_gemini.py` para probar **dos variantes de Gemini** (por ejemplo `google_genai:gemini-3.5-flash-lite` y `google_genai:gemini-3.5-flash`).
2. Envía **3 preguntas distintas** (puedes usar un ciclo `for` sobre una lista de preguntas) e imprime únicamente el texto limpio de cada respuesta usando `respuesta.text`.
3. Inspecciona una vez el objeto completo `print(respuesta)` para observar los metadatos que devuelve la API (ID, uso de tokens, tipo de objeto) y anota en un comentario qué encontraste.
