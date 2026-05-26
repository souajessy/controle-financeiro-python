import json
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


def adicionar_movimentacao(tipo, descricao, valor, categoria):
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

    print("Movimentação cadastrada com sucesso!")


def listar_movimentacoes():
    movimentacoes = carregar_dados()

    if not movimentacoes:
        print("Nenhuma movimentação cadastrada.")
        return

    print("\n--- Movimentações ---")

    for indice, item in enumerate(movimentacoes, start=1):
        print(f"""
{indice}. {item["descricao"]}
Tipo: {item["tipo"]}
Valor: R$ {item["valor"]:.2f}
Categoria: {item["categoria"]}
Data: {item["data"]}
""")


def calcular_saldo():
    movimentacoes = carregar_dados()

    receitas = 0
    despesas = 0

    for item in movimentacoes:
        if item["tipo"] == "receita":
            receitas += item["valor"]
        elif item["tipo"] == "despesa":
            despesas += item["valor"]

    saldo = receitas - despesas

    print("\n--- Resumo financeiro ---")
    print(f"Receitas: R$ {receitas:.2f}")
    print(f"Despesas: R$ {despesas:.2f}")
    print(f"Saldo: R$ {saldo:.2f}")


def listar_por_categoria():
    movimentacoes = carregar_dados()

    categorias = {}

    for item in movimentacoes:
        categoria = item["categoria"]

        if categoria not in categorias:
            categorias[categoria] = 0

        if item["tipo"] == "despesa":
            categorias[categoria] += item["valor"]

    if not categorias:
        print("Nenhuma categoria encontrada.")
        return

    print("\n--- Despesas por categoria ---")

    for categoria, valor in categorias.items():
        print(f"{categoria}: R$ {valor:.2f}")

        