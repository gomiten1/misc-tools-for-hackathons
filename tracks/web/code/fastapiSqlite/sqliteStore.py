"""Tabla SQLite en una línea, sin ORM ni dependencias (stdlib).

    from sqliteStore import Table
    notes = Table("notes", {"text": "text not null", "done": "integer default 0"})
    row = notes.add(text="comprar pan")       # {"id": 1, "text": ..., "done": 0}
    notes.all()                               # lista de dicts, más nuevos primero
    notes.all(done=0)                         # filtra por igualdad
    notes.get(1); notes.update(1, done=1); notes.delete(1)   # get -> dict|None, delete -> bool

Archivo por defecto: app.db (cámbialo con path=). Una conexión compartida con lock; para concurrencia real usa Postgres.
Los nombres de tabla/columnas se validan (no pases nombres de usuarios finales como columnas).
"""
import re
import sqlite3
import threading

_ident = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_conns: dict = {}
_lock = threading.RLock()


def _check(*names):
    for n in names:
        if not _ident.match(n):
            raise ValueError(f"nombre inválido: {n!r}")


class Table:
    def __init__(self, name: str, columns: dict, path: str = "app.db"):
        _check(name, *columns)
        self.name, self.columns = name, list(columns)
        with _lock:
            if path not in _conns:
                con = sqlite3.connect(path, check_same_thread=False)
                con.row_factory = sqlite3.Row
                _conns[path] = con
            self.db = _conns[path]
            cols = ", ".join(f"{c} {t}" for c, t in columns.items())
            self.db.execute(f"create table if not exists {name} (id integer primary key, {cols})")
            self.db.commit()

    def _fields(self, fields: dict):
        _check(*fields)
        unknown = set(fields) - set(self.columns)
        if unknown:
            raise ValueError(f"columnas desconocidas: {sorted(unknown)}")

    def add(self, **fields) -> dict:
        self._fields(fields)
        keys = list(fields)
        with _lock:
            cur = self.db.execute(
                f"insert into {self.name} ({', '.join(keys)}) values ({', '.join('?' * len(keys))})",
                [fields[k] for k in keys])
            self.db.commit()
            return self.get(cur.lastrowid)

    def get(self, rowId: int):
        with _lock:
            row = self.db.execute(f"select * from {self.name} where id = ?", (rowId,)).fetchone()
        return dict(row) if row else None

    def all(self, **where) -> list:
        self._fields(where)
        clause = " where " + " and ".join(f"{k} = ?" for k in where) if where else ""
        with _lock:
            rows = self.db.execute(f"select * from {self.name}{clause} order by id desc", list(where.values())).fetchall()
        return [dict(r) for r in rows]

    def update(self, rowId: int, **fields):
        self._fields(fields)
        if not fields:
            return self.get(rowId)
        with _lock:
            self.db.execute(f"update {self.name} set {', '.join(f'{k} = ?' for k in fields)} where id = ?",
                            [*fields.values(), rowId])
            self.db.commit()
        return self.get(rowId)

    def delete(self, rowId: int) -> bool:
        with _lock:
            cur = self.db.execute(f"delete from {self.name} where id = ?", (rowId,))
            self.db.commit()
        return cur.rowcount > 0
