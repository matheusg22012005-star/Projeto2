import tkinter as tk 
from tkinter import ttk
from tkinter import *
from tkinter import messagebox

janela = tk.Tk()
janela.title("Formulário")

#ENTRADA DE TEXTO
label_entrada = ttk.Label(janela, texto="Nome")  
label_entrada.pack()
entrada = tk.Entry(janela)
entrada.pack()
#CHECKBOX
checkbox = tk.IntVar()
check = tk.Checkbutton(janela, text="Aceito os Termos", variable=checkbox)
check.pack()
#OPÇÕES
opcao = 




#LISTBOX
lista = tk.Listbox(janela)
lista.insert(1 , "Python")
lista.insert(2 , "Java")
lista.insert(3 , "PHP")
lista.insert(4 , "Javascrit")
lista.pack()

#COMBOBOX
combo = ttk.Combobox(janela, values=["MG", "RJ","RS", "RN"])
combo.set("Selecione um Estado")
combo.pack()

#botão
def clicar():
    messagebox.showerror
bnt = 
janela.mainloop()
