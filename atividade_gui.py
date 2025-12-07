import tkinter as tk
from tkinter import messagebox
from pynput import mouse, keyboard
import time
from datetime import datetime

# VARIÁVEIS DE CONTROLE
monitorando = False
cliques = 0
teclas = 0
ultimo_movimento = None
inicio = None

def iniciar_monitoramento():
    global monitorando, cliques, teclas, ultimo_movimento, inicio

    if monitorando:
        messagebox.showinfo("Aviso", "O monitoramento já está ativo.")
        return

    monitorando = True
    cliques = 0
    teclas = 0
    ultimo_movimento = time.time()
    inicio = time.time()

    mouse_listener.start()
    keyboard_listener.start()

    atualizar_interface()

def parar_monitoramento():
    global monitorando
    monitorando = False
    messagebox.showinfo("Pausado", "Monitoramento pausado.")

def gerar_relatorio():
    if inicio is None:
        messagebox.showerror("Erro", "Você precisa INICIAR o monitoramento primeiro.")
        return

    fim = time.time()
    tempo_total = int(fim - inicio)
    tempo_inativo = int(fim - ultimo_movimento)
    tempo_ativo = tempo_total - tempo_inativo

    horario = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nome_arquivo = f"relatorio_{horario}.txt"

    with open(nome_arquivo, "w") as f:
        f.write("===== RELATÓRIO DE PRODUTIVIDADE =====\n\n")
        f.write(f"Data: {datetime.now().strftime('%d/%m/%Y')}\n")
        f.write(f"Horário: {datetime.now().strftime('%H:%M:%S')}\n\n")
        f.write(f"Total de cliques: {cliques}\n")
        f.write(f"Total de teclas: {teclas}\n\n")
        f.write(f"Tempo ativo: {tempo_ativo}s\n")
        f.write(f"Tempo inativo: {tempo_inativo}s\n")
        f.write("=======================================\n")

    messagebox.showinfo("Relatório gerado", f"Arquivo criado: {nome_arquivo}")

# LISTENERS
def on_click(x, y, button, pressed):
    global cliques, ultimo_movimento
    if monitorando and pressed:
        cliques += 1
        ultimo_movimento = time.time()

def on_press(key):
    global teclas, ultimo_movimento
    if monitorando:
        teclas += 1
        ultimo_movimento = time.time()

mouse_listener = mouse.Listener(on_click=on_click)
keyboard_listener = keyboard.Listener(on_press=on_press)

# INTERFACE TKINTER
def atualizar_interface():
    if monitorando:
        tempo_ativo = int(time.time() - ultimo_movimento)
        tempo_total = int(time.time() - inicio)
        tempo_inativo = tempo_total - tempo_ativo

        lbl_cliques_val.config(text=str(cliques))
        lbl_teclas_val.config(text=str(teclas))
        lbl_ativo_val.config(text=str(tempo_ativo))
        lbl_inativo_val.config(text=str(tempo_inativo))

    root.after(500, atualizar_interface)

root = tk.Tk()
root.title("Monitor de Produtividade")

# LAYOUT
tk.Label(root, text="Cliques:").grid(row=0, column=0)
lbl_cliques_val = tk.Label(root, text="0")
lbl_cliques_val.grid(row=0, column=1)

tk.Label(root, text="Teclas:").grid(row=1, column=0)
lbl_teclas_val = tk.Label(root, text="0")
lbl_teclas_val.grid(row=1, column=1)

tk.Label(root, text="Tempo ativo (s):").grid(row=2, column=0)
lbl_ativo_val = tk.Label(root, text="0")
lbl_ativo_val.grid(row=2, column=1)

tk.Label(root, text="Tempo inativo (s):").grid(row=3, column=0)
lbl_inativo_val = tk.Label(root, text="0")
lbl_inativo_val.grid(row=3, column=1)

btn_iniciar = tk.Button(root, text="Iniciar", command=iniciar_monitoramento)
btn_iniciar.grid(row=4, column=0, pady=10)

btn_parar = tk.Button(root, text="Parar", command=parar_monitoramento)
btn_parar.grid(row=4, column=1)

btn_relatorio = tk.Button(root, text="Gerar Relatório", command=gerar_relatorio)
btn_relatorio.grid(row=5, column=0, columnspan=2, pady=10)

root.mainloop()
