import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CLIENTES = os.path.join(BASE_DIR, "clientes.csv")
ARQUIVO_MENSAGENS = os.path.join(BASE_DIR, "mensagens.csv")


# =========================
# EXTRACT
# =========================

def carregar_clientes():
    clientes = []

    if not os.path.exists(ARQUIVO_CLIENTES):
        return clientes

    with open(ARQUIVO_CLIENTES, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            clientes.append(linha)

    return clientes


# =========================
# TRANSFORM
# =========================

def gerar_mensagem(nome):
    return (
        f"Olá {nome}, "
        f"aproveite nossas dicas exclusivas para melhorar sua vida financeira!"
    )


def transformar_dados(clientes):
    mensagens = []

    for cliente in clientes:
        nome = cliente["Nome"]

        mensagens.append({
            "Nome": nome,
            "Mensagem": gerar_mensagem(nome)
        })

    return mensagens


# =========================
# LOAD
# =========================

def salvar_mensagens(mensagens):

    with open(ARQUIVO_MENSAGENS, mode="w", newline="", encoding="utf-8") as arquivo:

        campos = ["Nome", "Mensagem"]

        escritor = csv.DictWriter(arquivo, fieldnames=campos)

        escritor.writeheader()

        for mensagem in mensagens:
            escritor.writerow(mensagem)


# =========================
# ADICIONAR CLIENTES
# =========================

def adicionar_cliente():

    nome = input("Digite o nome do cliente: ").strip()
    conta = input("Digite o número da conta: ").strip()
    cartao = input("Digite o número do cartão: ").strip()

    arquivo_existe = os.path.exists(ARQUIVO_CLIENTES)

    with open(ARQUIVO_CLIENTES, mode="a", newline="", encoding="utf-8") as arquivo:

        campos = ["Nome", "Conta", "Cartao"]

        escritor = csv.DictWriter(arquivo, fieldnames=campos)

        if not arquivo_existe or os.stat(ARQUIVO_CLIENTES).st_size == 0:
            escritor.writeheader()

        escritor.writerow({
            "Nome": nome,
            "Conta": conta,
            "Cartao": cartao
        })

    print("\n✔ Cliente adicionado com sucesso!")

    # 🔥 roda ETL automaticamente
    executar_etl()


# =========================
# EXIBIR MENSAGENS
# =========================

def exibir_mensagens():

    if not os.path.exists(ARQUIVO_MENSAGENS):
        print("\nNenhuma mensagem encontrada.\n")
        return

    print("\n===== MENSAGENS GERADAS =====\n")

    with open(ARQUIVO_MENSAGENS, mode="r", encoding="utf-8") as arquivo:

        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            print(f"- {linha['Mensagem']}")

    print()


# =========================
# EXECUTAR ETL
# =========================

def executar_etl():

    clientes = carregar_clientes()

    if not clientes:
        print("\nNenhum cliente encontrado.\n")
        return

    mensagens = transformar_dados(clientes)

    salvar_mensagens(mensagens)

    print("\nETL executado com sucesso!\n")


# =========================
# MENU
# =========================

def menu():

    while True:

        print("===== SISTEMA ETL =====")
        print("1 - Adicionar cliente")
        print("2 - Executar ETL")
        print("3 - Exibir mensagens")
        print("4 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            adicionar_cliente()

        elif opcao == "2":
            executar_etl()

        elif opcao == "3":
            exibir_mensagens()

        elif opcao == "4":
            print("\nEncerrando sistema...")
            break

        else:
            print("\nOpção inválida!\n")


# =========================
# INICIAR SISTEMA
# =========================

menu()