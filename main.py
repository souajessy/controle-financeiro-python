from financeiro import (
    adicionar_movimentacao,
    listar_movimentacoes,
    calcular_saldo,
    listar_por_categoria
)


def exibir_menu():
    print("""
========= Controle Financeiro =========

1. Adicionar receita
2. Adicionar despesa
3. Listar movimentações
4. Ver resumo financeiro
5. Ver despesas por categoria
0. Sair

=======================================
""")


def solicitar_dados(tipo):
    descricao = input("Descrição: ")

    try:
        valor = float(input("Valor: R$ "))
    except ValueError:
        print("Valor inválido. Tente novamente.")
        return

    categoria = input("Categoria: ")

    adicionar_movimentacao(tipo, descricao, valor, categoria)


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            solicitar_dados("receita")

        elif opcao == "2":
            solicitar_dados("despesa")

        elif opcao == "3":
            listar_movimentacoes()

        elif opcao == "4":
            calcular_saldo()

        elif opcao == "5":
            listar_por_categoria()

        elif opcao == "0":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()

    