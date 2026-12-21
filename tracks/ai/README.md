# IA / LLM

Fecha de la investigación: 2026-12-20. Los límites de los planes gratis **cambian y no pude confirmarlos en las páginas oficiales: verificar** en la consola de cada proveedor. Ver también [core/freeTiers.md](../../core/freeTiers.md).

## Qué elegir (solo gratis)

| Para | Elige | Notas / límites (verificar) |
|---|---|---|
| Chatbot | Ollama local (`ollama pull llama3.2`) o Groq | Ollama: sin límites, depende de tu GPU/RAM. Groq: rápido, límites por minuto y por día por modelo, 429 al pasarte |
| RAG | [ragMinimal.py](code/ragMinimal.py) para empezar; luego embeddings con Ollama (`nomic-embed-text`) + Chroma | El ingenuo (palabras clave) basta para un demo con pocos documentos |
| Visión | Gemini free tier (acepta imágenes) o Ollama con un modelo de visión (`llava`, `llama3.2-vision`) | Gemini: límites de RPM/RPD en AI Studio, verificar |
| Voz / speech | Whisper local (`faster-whisper`) para voz a texto; Web Speech API del navegador (sin instalar) | Groq también sirve Whisper, verificar que siga en el plan gratis |
| Agentes / tool use | Groq o Gemini con `tools` (formato OpenAI); Ollama solo con modelos que soporten tools | Modelos pequeños fallan en tool use: prueba antes, ten plan B sin agente |
| Demo público | Hugging Face Spaces (Gradio) | Plan CPU gratis, duerme por inactividad; verificar |

## Base URLs (docs oficiales, 2026-12-20)

| Proveedor | `LLM_BASE_URL` | Plan gratis |
|---|---|---|
| Ollama | `http://localhost:11434/v1` | Local, gratis |
| Groq | `https://api.groq.com/openai/v1` | Sí, con límites por organización y modelo (cifras de terceros contradictorias; verificar en console.groq.com) |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai` | Sí, con límites RPM/TPM/RPD por modelo (ver AI Studio; verificar). Google recomienda la API nativa si no usas librerías OpenAI |

Fuentes: [Groq OpenAI compat](https://console.groq.com/docs/openai), [Groq rate limits](https://console.groq.com/docs/rate-limits), [Gemini OpenAI compat](https://ai.google.dev/api/compatibility), [Gemini rate limits](https://ai.google.dev/gemini-api/docs/rate-limits).

## Usar como librería

Copia `chat.py` (y los que necesites) a tu proyecto. Cada archivo tiene su docstring con ejemplos.

```python
from chat import ask, askJson, chat
from ragMinimal import answer
from gradioDemo import makeChatUi

ask("Resume esto: ...", system="Responde en una línea")     # str
askJson('Devuelve {"tema": str, "tono": str} de: ...')      # dict ya parseado (reintenta si el JSON sale mal)
answer("./docs", "pregunta")                                 # RAG ingenuo sobre .txt
makeChatUi(system="Eres un tutor").launch()                  # UI de chat; makeChatUi(respond=f) para tu lógica
```

Config por `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` o por argumentos (`model=`, `baseUrl=`, `apiKey=`).

## Uso rápido (CLI)

```bash
cd code
# Ollama (default): ollama serve && ollama pull llama3.2
python chat.py "hola"
# Groq o Gemini (la key va en env, nunca en el código)
export LLM_BASE_URL=https://api.groq.com/openai/v1 LLM_API_KEY=... LLM_MODEL=<modelo vigente>
python chat.py "hola"
# UI
pip install gradio && python gradioDemo.py
# RAG sobre una carpeta de .txt
python ragMinimal.py ./docs "pregunta"
```

`LLM_MODEL` cambia seguido: mira la lista de modelos del proveedor el día del evento.

## Tips de prompt y demo

- **Respuestas de respaldo**: guarda a mano las respuestas de tus 3-5 preguntas del demo y úsalas si la API falla (ya hay un `try/except` en [gradioDemo.py](code/gradioDemo.py)).
- **Cache**: un `dict` o archivo JSON `prompt -> respuesta` evita gastar cuota y da demos repetibles.
- **Temperature**: 0-0.2 para extracción, clasificación y RAG; 0.7+ solo para creatividad.
- **JSON estructurado**: pide el esquema exacto en el prompt, un ejemplo, y "solo JSON"; valida con `json.loads` y reintenta si falla. Algunos proveedores aceptan `response_format={"type":"json_object"}` (verificar por modelo).
- **Rate limit**: `chat()` reintenta con espera si recibe 429 (3 intentos). Aun así, no hagas llamadas en bucle ni en cada tecla.
- **Prompt de sistema corto y concreto**: rol, formato de salida, idioma, qué hacer si no sabe.

## Trampas

- Gratis ≠ privado: los planes gratis pueden usar tus datos; no mandes datos personales reales.
- Wifi del evento saturada: lleva Ollama con el modelo ya descargado como plan B.
- Modelos grandes en Ollama sin GPU van a ~1-5 tokens/s: usa uno pequeño (1-3B).
- La key en el repo: usa env vars, `.env` en `.gitignore`.
- Un share link de Gradio (`share=True`) es temporal y público.

## Qué está probado

| Archivo | Estado |
|---|---|
| `code/chat.py` | **Probado** contra un servidor mock local (Bearer, modelo, ruta, reintento tras 429, error de conexión con mensaje claro, `ask` con system, `askJson` con respuesta inválida lanza `ValueError`). **Sin probar** `askJson` con JSON válido real (el mock devuelve texto). **Sin probar** contra Ollama, Groq ni Gemini reales |
| `code/gradioDemo.py` | **Probado parcialmente**: gradio 6.34.0, `makeChatUi()` construye `ChatInterface`. **Sin probar** `launch()` ni la UI en navegador |
| `code/ragMinimal.py` | **Probado** con el mock (recupera el fragmento correcto y lo mete en el prompt). **Sin probar** con un LLM real ni con muchos documentos |
