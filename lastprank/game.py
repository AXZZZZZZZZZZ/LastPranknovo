"""O joguinho em si (só tkinter, que já vem com o Python)."""
import random

PIADAS = [
    "Seu PC ligou. Parabéns, o dia já começou mal.",
    "Atualizando o Windows... brincadeira, ele só está pensando na vida.",
    "Erro 404: motivação não encontrada.",
    "Eu não sou vírus, sou só um amigo muito insistente.",
    "Você já tentou desligar e ligar? Eu sei que sim, foi assim que cheguei aqui.",
    "Dica: Ctrl+Alt+Del não resolve seus problemas pessoais.",
    "Seu histórico de navegador pediu demissão.",
    "Baixando mais RAM... 99%... 99%... 99%...",
]


def _jogar_console():
    print("== LastPrank ==")
    while True:
        print("\n" + random.choice(PIADAS))
        if input("Outra? [Enter = sim, q = sair] ").strip().lower() == "q":
            break


def jogar():
    try:
        import tkinter as tk
    except ImportError:  # Python sem tkinter
        return _jogar_console()

    pontos = {"n": 0}
    root = tk.Tk()
    root.title("LastPrank")
    root.geometry("420x220")
    root.attributes("-topmost", True)

    texto = tk.Label(root, text=random.choice(PIADAS), wraplength=380,
                     font=("Segoe UI", 13), pady=20)
    texto.pack(expand=True)
    placar = tk.Label(root, text="Piadas lidas: 1")
    placar.pack()
    pontos["n"] = 1

    def outra():
        texto.config(text=random.choice(PIADAS))
        pontos["n"] += 1
        placar.config(text=f"Piadas lidas: {pontos['n']}")

    barra = tk.Frame(root)
    barra.pack(pady=10)
    tk.Button(barra, text="Outra!", command=outra, width=10).pack(side="left", padx=5)
    tk.Button(barra, text="Fechar", command=root.destroy, width=10).pack(side="left", padx=5)

    root.mainloop()
