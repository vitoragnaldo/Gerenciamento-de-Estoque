import csv
import os

ARQUIVO_ESTOQUE = "estoque.csv"
estoque = {}


def carregar_estoque():
    if os.path.exists(ARQUIVO_ESTOQUE):
        with open(ARQUIVO_ESTOQUE, mode="r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            for linha in leitor:
                codigo, nome, quantidade = linha
                estoque[codigo] = {"nome": nome, "quantidade": int(quantidade)}


def salvar_estoque():
    with open(ARQUIVO_ESTOQUE, mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        for codigo, info in estoque.items():
            escritor.writerow([codigo, info["nome"], info["quantidade"]])


def cadastrar_produto():
    codigo = input("Código do produto: ")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade inicial: "))
    estoque[codigo] = {"nome": nome, "quantidade": quantidade}
    print(f"Produto '{nome}' cadastrado com sucesso.\n")
    salvar_estoque()


def atualizar_estoque():
    codigo = input("Código do produto: ")
    if codigo in estoque:
        operacao = input("Digite '+' para entrada ou '-' para saída: ")
        valor = int(input("Quantidade: "))
        if operacao == "+":
            estoque[codigo]["quantidade"] += valor
        elif operacao == "-":
            if valor <= estoque[codigo]["quantidade"]:
                estoque[codigo]["quantidade"] -= valor
            else:
                print("Erro: quantidade insuficiente no estoque.")
        else:
            print("Operação inválida.")
        salvar_estoque()
    else:
        print("Produto não encontrado.\n")


def excluir_produto():
    codigo = input("Código do produto a excluir: ")
    if codigo in estoque:
        del estoque[codigo]
        print("Produto excluído.\n")
        salvar_estoque()
    else:
        print("Produto não encontrado.\n")


def exibir_estoque():
    if estoque:
        print("\n📦 Estoque Atual:")
        for codigo, info in estoque.items():
            print(
                f"Código: {codigo} | Produto: {info['nome']} | Quantidade: {info['quantidade']}")
        print()
    else:
        print("Estoque vazio.\n")


def menu():
    carregar_estoque()
    while True:
        print("=== Sistema de Estoque com CSV ===")
        print("1 - Cadastrar produto")
        print("2 - Atualizar estoque")
        print("3 - Excluir produto")
        print("4 - Exibir estoque")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            atualizar_estoque()
        elif opcao == "3":
            excluir_produto()
        elif opcao == "4":
            exibir_estoque()
        elif opcao == "5":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida. Tente novamente.\n")


menu()
