"""Ejemplo de uso de apiBase + sqliteStore. Correr: uvicorn main:app --reload  (docs en /docs)
Copia sqliteStore.py y apiBase.py a tu proyecto y cambia la tabla."""
from apiBase import addCrud, makeApp
from sqliteStore import Table

app = makeApp("Demo")
addCrud(app, "/items", Table("items", {"text": "text not null"}))
