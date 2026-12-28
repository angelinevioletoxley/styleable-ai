import os
import sqlite3
import uuid
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

import psycopg
from fastapi import APIRouter, File, Form, Header, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool
from psycopg.rows import dict_row

from .common import read_image

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "styleable.db"
UPLOADS = ROOT / "uploads"
Category = Literal["tops", "bottoms", "dresses", "outerwear", "shoes", "accessories"]

SCHEMA = (
    "CREATE TABLE IF NOT EXISTS items (id TEXT PRIMARY KEY, user_id TEXT NOT NULL, "
    "name TEXT NOT NULL, category TEXT NOT NULL, image_file TEXT NOT NULL, created_at TEXT NOT NULL)"
)

# No login yet: the frontend sends a random UUID in the X-User-Id header.
router = APIRouter(prefix="/api/wardrobe", tags=["wardrobe"])


def query(sql: str, args: tuple = ()) -> tuple[list[dict], int]:
    """Run one statement on Neon (DATABASE_URL) or local SQLite. Returns (rows, affected count)."""
    url = os.getenv("DATABASE_URL")
    if url:
        with psycopg.connect(url, row_factory=dict_row, connect_timeout=15) as con:
            con.execute(SCHEMA)
            cur = con.execute(sql.replace("?", "%s"), args)
            return (cur.fetchall() if cur.description else []), cur.rowcount
    with closing(sqlite3.connect(DB)) as con:
        con.row_factory = sqlite3.Row
        with con:
            con.execute(SCHEMA)
            cur = con.execute(sql, args)
            return [dict(r) for r in cur.fetchall()], cur.rowcount


def view(row: dict) -> dict:
    return {
        "id": row["id"], "name": row["name"], "category": row["category"],
        "createdAt": row["created_at"], "imageUrl": f"/uploads/{row['image_file']}",
    }


@router.get("")
def list_items(category: Category | None = None, x_user_id: uuid.UUID = Header(...)):
    sql, args = "SELECT * FROM items WHERE user_id = ?", [str(x_user_id)]
    if category:
        sql += " AND category = ?"
        args.append(category)
    rows, _ = query(sql + " ORDER BY created_at", tuple(args))
    return [view(r) for r in rows]


@router.post("", status_code=201)
async def add_item(
    name: str = Form(..., max_length=120),
    category: Category = Form(...),
    image: UploadFile = File(...),
    x_user_id: uuid.UUID = Header(...),
):
    if not name.strip():
        raise HTTPException(400, "Name is required.")
    data, ext, _ = await read_image(image)
    item_id = str(uuid.uuid4())
    row = {
        "id": item_id, "user_id": str(x_user_id), "name": name.strip(), "category": category,
        "image_file": f"{item_id}.{ext}", "created_at": datetime.now(timezone.utc).isoformat(),
    }
    UPLOADS.mkdir(exist_ok=True)
    (UPLOADS / row["image_file"]).write_bytes(data)
    await run_in_threadpool(query, "INSERT INTO items VALUES (?, ?, ?, ?, ?, ?)", tuple(row.values()))
    return view(row)


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: str, x_user_id: uuid.UUID = Header(...)):
    owner = (item_id, str(x_user_id))
    rows, _ = query("SELECT image_file FROM items WHERE id = ? AND user_id = ?", owner)
    if not rows:
        raise HTTPException(404, "Item not found.")
    query("DELETE FROM items WHERE id = ? AND user_id = ?", owner)
    (UPLOADS / rows[0]["image_file"]).unlink(missing_ok=True)