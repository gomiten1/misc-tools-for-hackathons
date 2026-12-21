"""RAG ingenuo sin dependencias (usa chat.py). Recupera por solapamiento de palabras.

    from ragMinimal import retrieve, answer
    retrieve("docs", "pregunta", k=3)   -> [(archivo, trozo), ...]
    answer("docs", "pregunta")          -> str (el modelo responde solo con ese contexto)

CLI: python ragMinimal.py carpetaConTxt "pregunta"
"""
import pathlib
import re
import sys

from chat import chat


def words(text):
    return set(re.findall(r"\w{3,}", text.lower()))


def retrieve(folder, question, k=3, size=800):
    chunks = []
    for f in pathlib.Path(folder).glob("*.txt"):
        text = f.read_text(errors="replace")
        chunks += [(f.name, text[i:i + size]) for i in range(0, len(text), size)]
    q = words(question)
    return sorted(chunks, key=lambda c: -len(q & words(c[1])))[:k]


def answer(folder, question, k=3, **kwargs):
    ctx = "\n---\n".join(f"[{n}] {t}" for n, t in retrieve(folder, question, k=k))
    prompt = f"Responde solo con este contexto; si no esta, di que no lo sabes.\n\nContexto:\n{ctx}\n\nPregunta: {question}"
    kwargs.setdefault("temperature", 0)
    return chat([{"role": "user", "content": prompt}], **kwargs)


if __name__ == "__main__":
    print(answer(sys.argv[1], sys.argv[2]))
