from pynput import mouse, keyboard
import time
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

inicio = time.time()

def limpar_tela():
    print("\033c", end="")  # limpa terminal no Windows e Linux

while True:
    agora = datetime.now().strftime("%H:%M:%S")

    tempo_inativo = int(time.time() - ultimo_movimento)
    tempo_total = int(time.time() - inicio)
    tempo_ativo = tempo_total - tempo_inativo

    limpar_tela()
    print("==============================")
    print("   MONITOR DE PRODUTIVIDADE   ")
    print("==============================")
    print(f"Horário agora.......: {agora}")
    print(f"Cliques totais......: {cliques}")
    print(f"Teclas totais.......: {teclas}")
    print(f"Tempo ativo.........: {tempo_ativo}s")
    print(f"Tempo inativo.......: {tempo_inativo}s")
    print("==============================")
    time.sleep(1)
