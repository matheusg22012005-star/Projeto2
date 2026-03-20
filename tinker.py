import tkinter as tk
from tkinter import font
from PIL import Image, ImageTk

# Criando a janela
janela = tk.Tk()
janela.title("Exemplo de Janela com Imagem")
janela.geometry("500x400")

# Fonte em negrito
fonte_negrito = font.Font(family="Arial", size=14, weight="bold")

# Etiqueta em negrito
titulo = tk.Label(janela, text="Paisagem Natural", font=fonte_negrito)
titulo.pack(pady=10)

# Carregar imagem
imagem = Image.open("")  # coloque o caminho da sua imagem aqui
imagem = imagem.resize((300, 200))
img_tk = ImageTk.PhotoImage(imagem)

# Label da imagem
label_imagem = tk.Label(janela, image=img_tk)
label_imagem.pack(pady=10)

# Frase que descreve a imagem
descricao = tk.Label(
    janela,
    text="Uma bela paisagem natural com montanhas e céu azul.",
    font=("Arial", 11)
)
descricao.pack(pady=10)

# Executar janela
janela.mainloop()