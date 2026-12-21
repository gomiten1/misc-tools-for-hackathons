"""Chat UI con Gradio. pip install gradio  (usa chat.py)

    from gradioDemo import makeChatUi
    makeChatUi(system="Eres un tutor de mate").launch()          # chat directo al LLM
    makeChatUi(respond=miFuncion).launch()                        # miFuncion(message, history) -> str

Si el modelo falla, el chat responde un texto de respaldo en vez de romperse frente a los jueces.
Gradio 6: el historial llega como [{"role","content"}] (no existe el argumento type=).
CLI: python gradioDemo.py   (launch(share=True) da un link publico temporal)
"""
import gradio as gr

from chat import chat


def makeChatUi(respond=None, system="Eres un asistente util y breve. Responde en espanol.",
               title="Demo", examples=None, fallback="(el modelo no responde, intenta de nuevo)"):
    def defaultRespond(message, history):
        msgs = [{"role": "system", "content": system}]
        msgs += [{"role": m["role"], "content": m["content"]} for m in history]
        msgs.append({"role": "user", "content": message})
        return chat(msgs)

    fn = respond or defaultRespond

    def safe(message, history):
        try:
            return fn(message, history)
        except Exception as e:
            return f"{fallback}\n\n{e}"

    return gr.ChatInterface(safe, title=title, examples=examples)


if __name__ == "__main__":
    makeChatUi(examples=["Hola", "Que puedes hacer?"]).launch()
