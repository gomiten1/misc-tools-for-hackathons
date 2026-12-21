"""FastAPI listo para demo: CORS abierto + CRUD automático sobre una Table de sqliteStore.

    from apiBase import makeApp, addCrud
    from sqliteStore import Table
    app = makeApp("Mi API")
    addCrud(app, "/notes", Table("notes", {"text": "text not null"}))
    # GET /notes, POST /notes (JSON), GET/PATCH/DELETE /notes/{id}   -> docs en /docs

Correr: uvicorn main:app --reload
CORS abierto a "*": ciérralo si publicas algo real.
"""
from fastapi import Body, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


def makeApp(title: str = "API") -> FastAPI:
    app = FastAPI(title=title)
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
    return app


def addCrud(app: FastAPI, prefix: str, table) -> None:
    def must(rowId: int):
        row = table.get(rowId)
        if row is None:
            raise HTTPException(status_code=404, detail="no existe")
        return row

    @app.get(prefix)
    def listRows():
        return table.all()

    @app.post(prefix, status_code=201)
    def addRow(data: dict = Body(...)):
        try:
            return table.add(**data)
        except Exception as e:  # columnas inválidas o restricciones (not null, etc.)
            raise HTTPException(status_code=422, detail=str(e))

    @app.get(prefix + "/{rowId}")
    def getRow(rowId: int):
        return must(rowId)

    @app.patch(prefix + "/{rowId}")
    def updateRow(rowId: int, data: dict = Body(...)):
        must(rowId)
        try:
            return table.update(rowId, **data)
        except Exception as e:
            raise HTTPException(status_code=422, detail=str(e))

    @app.delete(prefix + "/{rowId}")
    def deleteRow(rowId: int):
        must(rowId)
        table.delete(rowId)
        return {"ok": True}
