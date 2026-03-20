import tkinter as tk
from tkinter import ttk
from tkinter import *
from tkinter import messagebox

janela = tk.Tk()
janela.title("Formulario de Cadastro")

def enviar():
    nome = entrada_nome.get()
    sobrenome = entrada_sobrenome.get()
    nascimento = entrada_nascimento.get()
    cpf = entrada_cpf.get()
    cep = entrada_cep.get()
    sexo = combo_sexo.get()
    estado = entrada_estado.get()
    cidade = entrada_cidade.get()

    msg = f"""Nome: {nome}
Sobrenome: {sobrenome}
Data de Nascimento: {nascimento}
CPF: {cpf}
CEP: {cep}
Sexo: {sexo}
Estado: {estado}
Cidade: {cidade}"""

    messagebox.showinfo("Cadastro realizado!", msg)

tk.Label(janela, text="Formulario de Cadastro", font=("Arial",20)).grid(column=1, pady = 20)

# Nome
tk.Label(janela, text="Nome:", font=("Arial")).grid(row=1, column=0)
entrada_nome = tk.Entry(janela, font=("Arial"))
entrada_nome.grid(row=1, column=1)

# Sobrenome
tk.Label(janela, text="Sobrenome:", font=("Arial")).grid(row=2, column=0)
entrada_sobrenome = tk.Entry(janela, font=("Arial"))
entrada_sobrenome.grid(row=2, column=1)

# Data de nascimento
tk.Label(janela, text="Data de Nascimento:", font=("Arial")).grid(row=3, column=0)
entrada_nascimento = tk.Entry(janela, font=("Arial"))
entrada_nascimento.grid(row=3, column=1)

# CPF
tk.Label(janela, text="CPF:", font=("Arial")).grid(row=4, column=0)
entrada_cpf = tk.Entry(janela, font=("Arial"))
entrada_cpf.grid(row=4, column=1)

# CEP
tk.Label(janela, text="CEP:", font=("Arial")).grid(row=5, column=0)
entrada_cep = tk.Entry(janela, font=("Arial"))
entrada_cep.grid(row=5, column=1)

# Sexo (combobox)
tk.Label(janela, text="Sexo:", font=("Arial")).grid(row=6, column=0)
combo_sexo = ttk.Combobox(janela, font=("Arial"), values=["Masculino", "Feminino", "Outro"])
combo_sexo.grid(row=6, column=1)

# Estado
tk.Label(janela, text="Estado:", font=("Arial")).grid(row=7, column=0)
entrada_estado = tk.Entry(janela, font=("Arial"))
entrada_estado.grid(row=7, column=1)

# Cidade
tk.Label(janela, text="Cidade:", font=("Arial")).grid(row=8, column=0)
entrada_cidade = tk.Entry(janela, font=("Arial"))
entrada_cidade.grid(row=8, column=1)

# Botão
tk.Button(janela, text="Cadastrar", command=enviar).grid(row=9, column=1, pady=20)

janela.mainloop()