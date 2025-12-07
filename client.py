import time
import threading
import json
from datetime import datetime
import requests
from pynput import mouse, keyboard
import psutil

SERVER_URL = "http://127.0.0.1:8000/ingest"
EMPLOYEE_ID = "emp_001"
SEND_INTERVAL = 10  # envia a cada 10 segundos

metrics = {
    "mouse_clicks": 0,
    "keys_pressed": 0,
    "last_input_ts": time.time()
}

def on_click(x, y, button, pressed):
    if pressed:
        metrics["mouse_clicks"] += 1
        metrics["last_input_ts"] = time.time()

def on_press(key):
    metrics["keys_pressed"] += 1
    metrics["last_input_ts"] = time.time()

def monitor_inputs():
    mouse_listener = mouse.Listener(on_click=on_click)
    keyboard_listener = keyboard.Listener(on_press=on_press)
    mouse_listener.start()
    keyboard_listener.start()
    mouse_listener.join()
    keyboard_listener.join()

def get_active_app():
    try:
        proc = psutil.Process(psutil.Process().pid)
        return proc.name()
    except:
        return "unknown"

def sender_loop():
    while True:
        now = time.time()
        idle = now - metrics["last_input_ts"]

        data = {
            "employee_id": EMPLOYEE_ID,
            "timestamp": datetime.utcnow().isoformat(),
            "mouse_clicks": metrics["mouse_clicks"],
            "keys_pressed": metrics["keys_pressed"],
            "idle_seconds": int(idle),
            "active_app": get_active_app()
        }

        try:
            requests.post(SERVER_URL, json=data)
            metrics["mouse_clicks"] = 0
            metrics["keys_pressed"] = 0
        except Exception as e:
            print("Erro no envio:", e)

        time.sleep(SEND_INTERVAL)

if __name__ == "__main__":
    t1 = threading.Thread(target=monitor_inputs, daemon=True)
    t2 = threading.Thread(target=sender_loop, daemon=True)
    t1.start()
    t2.start()

    print("Cliente monitorando… Pressione CTRL+C para parar.")
    while True:
        time.sleep(1)
