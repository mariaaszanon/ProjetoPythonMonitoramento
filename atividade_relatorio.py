from pynput import mouse, keyboard
import time
from datetime import datetime

cliques = 0
teclas = 0
ultimo_movimento = time.time()
inicio = time.time()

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

print("Monitorando... Pressione CTRL+C para parar e gerar relatório.")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    fim = time.time()
    tempo_total = int(fim - inicio)
    tempo_inativo = int(fim - ultimo_movimento)
    tempo_ativo = tempo_total - tempo_inativo

    # cria nome automático com data e hora
    horario = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nome_arquivo = f"relatorio_{horario}.txt"

    with open(nome_arquivo, "w") as f:
        f.write("===== RELATÓRIO DE PRODUTIVIDADE =====\n\n")
        f.write(f"Data: {datetime.now().strftime('%d/%m/%Y')}\n")
        f.write(f"Horário do Relatório: {datetime.now().strftime('%H:%M:%S')}\n\n")
        f.write(f"Total de cliques: {cliques}\n")
        f.write(f"Total de teclas: {teclas}\n\n")
        f.write(f"Tempo total monitorado: {tempo_total}s\n")
        f.write(f"Tempo ativo: {tempo_ativo}s\n")
        f.write(f"Tempo inativo: {tempo_inativo}s\n\n")
        f.write("=======================================\n")

    print(f"\nRelatório gerado como: {nome_arquivo}")
