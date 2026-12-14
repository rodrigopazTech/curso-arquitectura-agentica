**Pre-requisito (antes de la Clase 1):** Guía breve en PDF/Markdown para que el alumno instale `uv`, abra VS Code, sincronice el entorno y dependencias del proyecto con `uv sync` (que gestiona Python y el `.venv` automáticamente a partir de `pyproject.toml` y `uv.lock`) y guarde su API Key gratuita de Google Gemini en un archivo `.env`.

## Módulo 1: Building a Deep Agent (Clases 1 a 6)

### Clase 1: ¿Qué es una API de IA y qué es un Agent Harness?

* **Referencia oficial:** *Module 1 — Lesson 1: Deep Agents Overview*.
* **Diagrama IA:** Comparativa visual de 3 niveles: llamada simple a API (Prompt → Respuesta) vs. Framework (LangChain/LangGraph) vs. *Agent Harness* (Deep Agents como "caja de herramientas lista" con bucle, archivos y planificación).
* **Live coding:** Script mínimo llamando a Gemini vía `init_chat_model` para desmitificar qué es una API, un JSON de respuesta y una variable de entorno (`.env`).
* **Tarea:** Cambiar el modelo/temperatura de Gemini en el script y hacer 3 preguntas distintas imprimiendo solo el texto limpio de la respuesta.

### Clase 2: Tu primer Deep Agent y selección de Modelos

* **Referencia oficial:** *Module 1 — Lesson 2: Running a Deep Agent & Lesson 3: Models*.
* **Diagrama IA:** El ciclo de pensamiento de un agente (*Input → Modelo decide → Ejecuta → Responde*) mostrando dónde entra Gemini como "cerebro" intercambiable.
* **Live coding:** Creación y ejecución de `create_deep_agent(model=...)` con Gemini, explicando qué es una función, un parámetro y cómo leer la estructura del diccionario `messages` que devuelve.
* **Tarea:** Crear un agente básico con Gemini y probar el mismo *prompt* con dos variantes del modelo (ej. `gemini-3.5-flash-lite` vs. `gemini-3.5-flash`) comparando velocidad y detalle.

### Clase 3: Anatomía del System Prompt

* **Referencia oficial:** *Module 1 — Lesson 4: The System Prompt*.
* **Diagrama IA:** El *System Prompt* como el "manual de puesto" de un empleado nuevo (Rol, Reglas, Formato de salida y Límites) antes de recibir la orden del usuario.
* **Live coding:** Uso del parámetro `system_prompt` en `create_deep_agent` para transformar el comportamiento de un agente genérico en un asistente estricto (ej. tutor o clasificador con reglas claras).
* **Tarea:** Escribir un *System Prompt* para un "Asistente de Recetas" o "Asistente de Viajes" que obligue al agente a responder siempre en 3 puntos y preguntar presupuesto antes de sugerir.

### Clase 4: Tools personalizadas y Model Context Protocol (MCP)

* **Referencia oficial:** *Module 1 — Lesson 5: Tools & Lesson 6: MCP*.
* **Diagrama IA:** El LLM como un cerebro sin manos; las *Tools* como sus manos locales (funciones Python) y *MCP* como un "enchufe universal USB-C" para conectar herramientas externas estándar.
* **Live coding:** Escribir 1 función sencilla en Python con *docstring* (el agente lee el *docstring* para saber cuándo usarla) y pasarla en `tools=[...]`; luego conectar un servidor MCP de ejemplo para mostrar cómo el agente descubre herramientas externas.
* **Tarea:** Crear una *tool* propia en Python (ej. calculadora de descuentos o conversor de divisas) con su *docstring* claro y verificar en consola que el agente la invoca correctamente.

### Clase 5: Mensajes, Threads y Checkpointers (Memoria de sesión)

* **Referencia oficial:** *Module 1 — Lesson 7: Messages, Threads, and Checkpointers*.
* **Diagrama IA:** Hilos (*Threads*) como carpetas de chat independientes con un ID (`thread_id`), y el *Checkpointer* como la "partida guardada" de un videojuego después de cada turno.
* **Live coding:** Configurar `MemorySaver` como *checkpointer* y pasar `config={"configurable": {"thread_id": "1"}}` para demostrar que el agente recuerda el turno anterior y olvida si cambias el `thread_id`.
* **Tarea:** Simular una conversación de 3 turnos donde el alumno le dice su nombre y objetivo en el turno 1, y en el turno 3 comprueba que el agente lo recuerda usando el mismo `thread_id`.

### Clase 6: Human-in-the-Loop (HITL) e Integración del Módulo 1

* **Referencia oficial:** *Module 1 — Lesson 8: HITL & Test Your Skills*.
* **Diagrama IA:** Semáforo de aprobación antes de una acción crítica: el agente se pausa (*interrupt*), el humano revisa y decide (**Aprobar**, **Editar** o **Rechazar**), y el agente continúa.
* **Live coding:** Configurar `interrupt_on` sobre una *tool* sensible (ej. `enviar_correo` o `borrar_registro`), capturar la pausa en Python y reanudar la ejecución con la decisión del usuario.
* **Tarea:** Implementar una *tool* simulada de "transferencia bancaria" o "publicación en redes" protegida con HITL donde el usuario deba confirmar en consola antes de ejecutarse.

## Módulo 2: Execution Environment (Clases 7 y 8)

### Clase 7: Entorno de ejecución y Filesystem Backends

* **Referencia oficial:** *Module 2 — Lesson 1: The Deep Agent Environment & Lesson 2: The Filesystem Backends*.
* **Diagrama IA:** El sistema de archivos como el "escritorio de trabajo" del agente: diferencia entre memoria virtual en RAM (*StateBackend*) y archivos reales en disco (*FilesystemBackend*).
* **Live coding:** Configurar un *Filesystem Backend* apuntando a una carpeta segura de pruebas para que el agente cree, lea y edite archivos `.txt` o `.md` automáticamente.
* **Tarea:** Pedirle al agente que lea un archivo `notas.txt` con texto desordenado en una carpeta local y genere un archivo nuevo `resumen.md` limpio en disco.

### Clase 8: Sandboxes, LocalShell y Code Interpreter

* **Referencia oficial:** *Module 2 — Lesson 3: Sandboxes and LocalShell & Lesson 4: Interpreter*.
* **Diagrama IA:** Diferencia entre darle al agente acceso directo a tu computadora (*LocalShell* — alto riesgo) vs. encerrarlo en una "caja de arena" aislada (*Sandbox* / *Interpreter*) para correr código.
* **Live coding:** Demostración controlada de ejecución de código/comandos mediante *Interpreter* o *Sandbox* para que el agente resuelva un cálculo o análisis de datos escribiendo y corriendo Python por su cuenta.
* **Tarea:** Darle al agente un pequeño CSV de ventas (5 filas) para que escriba código, lo ejecute en su entorno y devuelva el total y el promedio sin que tú programes la fórmula.

## Módulo 3: Context Management (Clases 9 a 11)

### Clase 9: Gestión de contexto: Summarization y Context Offload

* **Referencia oficial:** *Module 3 — Lesson 1: Summarization and Offload*.
* **Diagrama IA:** La ventana de contexto del LLM como una "mesa pequeña": si se llena de papeles viejos, se satura; *Summarization* resume la charla vieja y *Offload* guarda documentos pesados en archivos para leerlos solo cuando hacen falta.
* **Live coding:** Simular una conversación o resultado de herramienta muy largo y observar cómo el *harness* resume el historial o descarga resultados extensos al sistema de archivos sin romper el límite de tokens.
* **Tarea:** Hacer que el agente procese un texto largo guardado en archivo usando *offload* (leyéndolo por partes o resumiendo) y responder 2 preguntas puntuales sobre su contenido.

### Clase 10: Skills (Habilidades modulares)

* **Referencia oficial:** *Module 3 — Lesson 2: Skills*.
* **Diagrama IA:** Los *Skills* como "cartuchos de Nintendo" o manuales bajo demanda: en lugar de meter 10 páginas de instrucciones en el *System Prompt*, el agente carga un `SKILL.md` solo cuando la tarea lo requiere.
* **Live coding:** Crear una carpeta de *skill* sencilla con un archivo `SKILL.md` (instrucciones de formato o flujo específico) y conectarlo al Deep Agent para ver cómo lo carga dinámicamente.
* **Tarea:** Diseñar un *skill* propio en un `SKILL.md` (ej. formato estándar para redactar reportes de errores o minutas de reunión) y probar que el agente sigue esas reglas al invocarlo.

### Clase 11: Memoria persistente entre sesiones

* **Referencia oficial:** *Module 3 — Lesson 3: Memory*.
* **Diagrama IA:** Diferencia entre memoria de corto plazo (*Thread* actual) y memoria de largo plazo (*Store* persistente): un cuaderno de notas sobre el usuario que sobrevive aunque cierres el programa y abras un chat nuevo.
* **Live coding:** Configurar el almacenamiento de memoria persistente para guardar preferencias del usuario en una sesión (`thread_id="A"`) y recuperarlas automáticamente en otra sesión nueva (`thread_id="B"`).
* **Tarea:** Construir un mini-asistente que recuerde el idioma favorito y el nivel técnico del usuario entre dos ejecuciones distintas del script.

## Módulo 4: Delegation (Clases 12 y 13)

### Clase 12: Delegación y equipo estático de Subagentes

* **Referencia oficial:** *Module 4 — Lesson 1: Delegation & Lesson 2: Building a Subagent Team*.
* **Diagrama IA:** El agente principal como "Gerente de Proyecto" que no hace todo solo, sino que delega tareas aisladas a especialistas (*Subagentes*), evitando que la mesa de trabajo del gerente se llene de ruido.
* **Live coding:** Definir 2 subagentes especializados (ej. un "Investigador" y un "Redactor") con sus propios *prompts* y *tools*, y conectarlos al agente orquestador principal.
* **Tarea:** Crear un equipo de 2 subagentes (ej. "Analista de Pros" y "Analista de Contras") para que el agente principal entregue una recomendación balanceada sobre un tema.

### Clase 13: Subagentes Dinámicos

* **Referencia oficial:** *Module 4 — Lesson 3: Dynamic Subagents*.
* **Diagrama IA:** Diferencia entre equipo fijo (roles definidos antes de correr) vs. equipo dinámico (el agente principal decide en tiempo de ejecución crear o invocar subagentes según la complejidad del problema).
* **Live coding:** Adaptación del laboratorio oficial de *Dynamic Subagents* con Gemini, mostrando en consola cómo se crean subtareas paralelas o dinámicas según el *input*.
* **Tarea:** Probar el agente dinámico con una petición compuesta (ej. "compara 3 tecnologías distintas") y documentar en un comentario cuántos subagentes generó y qué hizo cada uno.

## Módulo 5: Putting It All Together y Cierre (Clases 14 a 16)

### Clase 14: Arquitectura del Sales Assistant y Despliegue Local

* **Referencia oficial:** *Module 5 — Lesson 1: Project Overview & Lesson 2: Local Deployment*.
* **Diagrama IA:** Mapa completo del *Sales Assistant* conectando todo lo aprendido (Gemini + Tools + Memoria + Subagentes + Archivos) y cómo se expone como servidor local.
* **Live coding:** Revisión de la estructura del proyecto *Sales Assistant* de `lca-deepagents` y levantamiento del despliegue local paso a paso (`langgraph dev` / interfaz web local).
* **Tarea:** Levantar el servidor local en su propia máquina, enviar una consulta desde la interfaz y capturar una captura o log de respuesta exitosa.

### Clase 15: Live Coding completo del Sales Assistant

* **Referencia oficial:** *Module 5 — Lesson 3: The Sales Assistant*.
* **Diagrama IA:** Flujo de datos de principio a fin en una consulta real de ventas (desde la petición del cliente hasta la consulta de herramientas y generación del entregable).
* **Live coding:** Recorrido y ejecución comentada de la lógica principal del *Sales Assistant* adaptado a Gemini, mostrando cómo interactúan el *system prompt*, las herramientas y los subagentes.
* **Tarea:** Modificar una regla del *System Prompt* o agregar un dato de prueba en el *Sales Assistant* local para personalizar el tono o formato de su respuesta.

### Clase 16: Observabilidad con LangSmith y Ruta de Cierre (20% restante)

* **Referencia oficial:** Cierre + introducción conceptual a *Module 5 (L4–L5)* y *Module 6 (Managed Agents)*.
* **Diagrama IA:** Rayos X de un agente con LangSmith (ver cada paso, token y error en una línea de tiempo) + mapa del salto hacia *Subagentes Asíncronos* y *Managed Agents* en producción.
* **Live coding:** Activar el trazado en LangSmith con `LANGSMITH_API_KEY` sobre una ejecución de las clases anteriores para inspeccionar latencia, llamadas a *tools* y costos de tokens en vivo.
* **Cierre (para llevarse el 100%):** Entrega de la **Guía de Autoestudio Avanzado** con los diagramas y enlaces comentados a las 4 lecciones finales del repo oficial (*Asynchronous Subagents*, *Advanced Sales Assistant* y *Managed Agents*) para quienes quieran llevar su agente a producción después del curso.