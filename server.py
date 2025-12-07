from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# Criar o banco SQLite
conn = sqlite3.connect("monitor.db", check_same_thread=False)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT,
    timestamp TEXT,
    mouse_clicks INTEGER,
    keys_pressed INTEGER,
    idle_seconds INTEGER,
    active_app TEXT
)
""")
conn.commit()

class Payload(BaseModel):
    employee_id: str
    timestamp: str
    mouse_clicks: int
    keys_pressed: int
    idle_seconds: int
    active_app: str

@app.post("/ingest")
async def ingest(payload: Payload):
    cur.execute("""
    INSERT INTO metrics (employee_id, timestamp, mouse_clicks, keys_pressed, idle_seconds, active_app)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (payload.employee_id, payload.timestamp, payload.mouse_clicks, payload.keys_pressed, payload.idle_seconds, payload.active_app))
    conn.commit()
    return {"status": "ok"}

@app.get("/metrics/{employee_id}")
async def get_metrics(employee_id: str):
    cur.execute("SELECT * FROM metrics WHERE employee_id=? ORDER BY id DESC LIMIT 50", (employee_id,))
    return cur.fetchall()
