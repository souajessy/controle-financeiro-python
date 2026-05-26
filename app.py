import json
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

ARQUIVO_DADOS = "dados.json"


def carregar_dados():
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def salvar_dados(movimentacoes):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(movimentacoes, arquivo, indent=4, ensure_ascii=False)


def adicionar_movimentacao(tipo):
    descricao = entrada_descricao.get()
    valor = entrada_valor.get()
    categoria = entrada_categoria.get()

    if not descricao or not valor or not categoria:
        messagebox.showwarning("Atenção", "Preencha todos os campos.")
        return

    try:
        valor = float(valor.replace(",", "."))
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor válido.")
        return

    movimentacoes = carregar_dados()

    nova_movimentacao = {
        "tipo": tipo,
        "descricao": descricao,
        "valor": valor,
        "categoria": categoria,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    }

    movimentacoes.append(nova_movimentacao)
    salvar_dados(movimentacoes)

    limpar_campos()
    atualizar_tabela()
    atualizar_resumo()

    messagebox.showinfo("Sucesso", "Movimentação cadastrada com sucesso!")


def limpar_campos():
    entrada_descricao.delete(0, tk.END)
    entrada_valor.delete(0, tk.END)
    entrada_categoria.delete(0, tk.END)


def atualizar_tabela():
    for item in tabela.get_children():
        tabela.delete(item)

    movimentacoes = carregar_dados()

    for item in movimentacoes:
        tabela.insert(
            "",
            tk.END,
            values=(
                item["data"],
                item["tipo"],
                item["descricao"],
                item["categoria"],
                f'R$ {item["valor"]:.2f}'
            )
        )


def atualizar_resumo():
    movimentacoes = carregar_dados()

    receitas = 0
    despesas = 0

    for item in movimentacoes:
        if item["tipo"] == "receita":
            receitas += item["valor"]
        elif item["tipo"] == "despesa":
            despesas += item["valor"]

    saldo = receitas - despesas

    label_receitas.config(text=f"Receitas: R$ {receitas:.2f}")
    label_despesas.config(text=f"Despesas: R$ {despesas:.2f}")
    label_saldo.config(text=f"Saldo: R$ {saldo:.2f}")


# Janela principal
janela = tk.Tk()
janela.title("Controle Financeiro Pessoal")
janela.geometry("800x500")

# Título
titulo = tk.Label(
    janela,
    text="Controle Financeiro Pessoal",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=10)

# Formulário
frame_formulario = tk.Frame(janela)
frame_formulario.pack(pady=10)

tk.Label(frame_formulario, text="Descrição").grid(row=0, column=0, padx=5, pady=5)
entrada_descricao = tk.Entry(frame_formulario, width=25)
entrada_descricao.grid(row=1, column=0, padx=5)

tk.Label(frame_formulario, text="Valor").grid(row=0, column=1, padx=5, pady=5)
entrada_valor = tk.Entry(frame_formulario, width=15)
entrada_valor.grid(row=1, column=1, padx=5)

tk.Label(frame_formulario, text="Categoria").grid(row=0, column=2, padx=5, pady=5)
entrada_categoria = tk.Entry(frame_formulario, width=20)
entrada_categoria.grid(row=1, column=2, padx=5)

# Botões
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

botao_receita = tk.Button(
    frame_botoes,
    text="Adicionar Receita",
    command=lambda: adicionar_movimentacao("receita"),
    width=20
)
botao_receita.grid(row=0, column=0, padx=10)

botao_despesa = tk.Button(
    frame_botoes,
    text="Adicionar Despesa",
    command=lambda: adicionar_movimentacao("despesa"),
    width=20
)
botao_despesa.grid(row=0, column=1, padx=10)

# Resumo financeiro
frame_resumo = tk.Frame(janela)
frame_resumo.pack(pady=10)

label_receitas = tk.Label(frame_resumo, text="Receitas: R$ 0.00", font=("Arial", 11, "bold"))
label_receitas.grid(row=0, column=0, padx=20)

label_despesas = tk.Label(frame_resumo, text="Despesas: R$ 0.00", font=("Arial", 11, "bold"))
label_despesas.grid(row=0, column=1, padx=20)

label_saldo = tk.Label(frame_resumo, text="Saldo: R$ 0.00", font=("Arial", 11, "bold"))
label_saldo.grid(row=0, column=2, padx=20)

# Tabela
colunas = ("Data", "Tipo", "Descrição", "Categoria", "Valor")

tabela = ttk.Treeview(janela, columns=colunas, show="headings")

for coluna in colunas:
    tabela.heading(coluna, text=coluna)
    tabela.column(coluna, width=140)

tabela.pack(pady=10, fill="both", expand=True)

# Carregar dados ao abrir
atualizar_tabela()
atualizar_resumo()

# Iniciar aplicação
janela.mainloop()

