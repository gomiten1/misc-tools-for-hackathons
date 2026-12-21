"""Cliente minimo (solo stdlib) para cualquier API compatible con OpenAI /chat/completions.

Uso como libreria (copia este archivo a tu proyecto):
    from chat import ask, askJson, chat
    ask("Resume esto: ...", system="Responde en una linea")      -> str
    askJson("Dame {\"nombre\": str, \"edad\": int} de: ...")       -> dict/list
    chat([{"role": "user", "content": "hola"}])                    -> str

Config por variables de entorno (o argumentos baseUrl/apiKey/model):
  LLM_BASE_URL  default http://localhost:11434/v1  (Ollama)
  LLM_API_KEY   default "" (Ollama no la pide)
  LLM_MODEL     default llama3.2

Base URLs (verificadas en docs oficiales el 2026-12-20; los modelos y limites cambian, verificar):
  Ollama  http://localhost:11434/v1
  Groq    https://api.groq.com/openai/v1
  Gemini  https://generativelanguage.googleapis.com/v1beta/openai

CLI:  python chat.py "hola"
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request


def chat(messages, temperature=0.7, retries=3, model=None, baseUrl=None, apiKey=None):
    """messages: [{"role": "user", "content": "..."}]. Devuelve el texto de la respuesta."""
    base = (baseUrl or os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1")).rstrip("/")
    key = apiKey or os.environ.get("LLM_API_KEY")
    body = {"model": model or os.environ.get("LLM_MODEL", "llama3.2"), "messages": messages, "temperature": temperature}
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    for attempt in range(retries):
        req = urllib.request.Request(base + "/chat/completions", json.dumps(body).encode(), headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:  # rate limit: espera y reintenta
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:300]}") from None
        except urllib.error.URLError as e:
            raise RuntimeError(f"No se pudo conectar a {base}: {e.reason}") from None


def ask(prompt, system=None, **kwargs):
    """Atajo: un prompt (y system opcional) -> texto. kwargs van a chat()."""
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    return chat(messages, **kwargs)


def askJson(prompt, system=None, retries=2, **kwargs):
    """Pide JSON y lo devuelve ya parseado. Quita ```json ... ``` y reintenta si no parsea."""
    kwargs.setdefault("temperature", 0)
    system = (system + "\n" if system else "") + "Responde SOLO con JSON valido, sin texto extra."
    for attempt in range(retries + 1):
        text = ask(prompt, system=system, **kwargs)
        text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            if attempt == retries:
                raise ValueError("el modelo no devolvio JSON valido: " + text[:200]) from None


if __name__ == "__main__":
    print(ask(" ".join(sys.argv[1:]) or "hola"))
