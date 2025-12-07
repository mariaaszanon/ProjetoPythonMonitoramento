from pynput import mouse, keyboard
import time
import psutil
from datetime import datetime

cliques = 0
teclas = 0
ultimo_movimento = time.time()

def on_click(x, y, button, pressed):
    global cliques, ultimo_movimento
    if pressed:
        cliques += 1
        ultimo_movimento = time.time()

def on_press(key):
    global teclas, ultimo_movimento
    teclas += 1
    ultimo_movimento = time.time()

mouse_listener = mouse.Listener(on_click=on_click)
keyboard_listener = keyboard.Listener(on_press=on_press)

mouse_listener.start()
keyboard_listener.start()

print("Monitorando atividade... Pressione CTRL+C para parar.")

try:
    while True:
        agora = datetime.now().strftime("%H:%M:%S")
        tempo_inativo = int(time.time() - ultimo_movimento)

        print(f"[{agora}] Cliques: {cliques} | Teclas: {teclas} | Inativo há: {tempo_inativo}s", end="\r")

        time.sleep(1)

except KeyboardInterrupt:
    print("\n*** Relatório Final ***")
    print(f"Total de cliques: {cliques}")
    print(f"Total de teclas: {teclas}")
