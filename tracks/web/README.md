# Web / full-stack

## Stack por defecto (todo gratis)

| Capa | Elige | Por qué |
|---|---|---|
| Front rápido, sin build | [code/singlePage.html](code/singlePage.html) (Tailwind CDN) | Cero setup; sirve para demos y para el equipo sin experiencia en front |
| Front serio | Next.js + Tailwind + shadcn/ui | Componentes listos, deploy en Vercel en un comando |
| Backend Python | [code/fastapiSqlite](code/fastapiSqlite) | Docs en `/docs`; `sqliteStore.py` y `apiBase.py` son importables y se reusan tal cual |
| DB + auth sin backend | Supabase ([code/supabase](code/supabase)) | Postgres, login (Google, magic link), RLS |
| Deploy | [quickDeploy](../../core/deploy/quickDeploy.md) | |

Regla: usa lo que tu equipo ya domina. Este stack es para cuando nadie tiene preferencia.

## Usar como librería

Copia `sqliteStore.py` y `apiBase.py` a tu proyecto (o corre desde esa carpeta). Cada archivo tiene su docstring con ejemplos.

```python
from apiBase import makeApp, addCrud
from sqliteStore import Table

app = makeApp("Mi API")                                    # FastAPI + CORS abierto
addCrud(app, "/notes", Table("notes", {"text": "text not null", "done": "integer default 0"}))
# GET/POST /notes, GET/PATCH/DELETE /notes/{id}
```

`Table` también sirve sin FastAPI: `add(**campos)`, `get(id)`, `all(**filtros)`, `update(id, **campos)`, `delete(id)`.

## Probar la API + front local

```bash
cd code/fastapiSqlite
uv venv && source .venv/bin/activate   # o python -m venv .venv
uv pip install -r requirements.txt   # o pip install
uvicorn main:app --reload
# abre ../singlePage.html en el navegador
```

## Qué está probado

| Archivo | Estado |
|---|---|
| `fastapiSqlite/sqliteStore.py`, `apiBase.py`, `main.py` | Probados 2026-12-20 con TestClient: crear (201), listar, get, PATCH, borrar, 404, 422 por columnas inválidas o faltantes, CORS `*`, nombre de tabla malicioso rechazado |
| `singlePage.html` | **Sin probar** en navegador (misma API que arriba) |
| `supabase/*` | **Sin probar** (necesita un proyecto Supabase) |

## Trampas

- CORS: si el front no llega a la API, revisa el middleware (ya abierto a `*`; ciérralo si publicas algo real).
- SQLite en Railway/Render sin volumen se borra al redeploy; para datos que deban sobrevivir usa Supabase.
- `localhost` en el front no funciona desde el celular de un juez: cambia `API` por la URL pública.
