import csv
import os


# =========================
# EXTRACT
# =========================

def carregar_clientes(nome_arquivo):
    clientes = []

    with open(nome_arquivo, mode="r", encoding="utf-8") as arquivo:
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

def salvar_mensagens(nome_arquivo, mensagens):

    with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:

        campos = ["Nome", "Mensagem"]

        escritor = csv.DictWriter(arquivo, fieldnames=campos)

        escritor.writeheader()

        for mensagem in mensagens:
            escritor.writerow(mensagem)


# =========================
# EXECUÇÃO
# =========================

clientes = carregar_clientes("clientes.csv")

mensagens = transformar_dados(clientes)

salvar_mensagens("mensagens.csv", mensagens)

print("Processo ETL executado com sucesso!")

# Mostra onde o arquivo foi salvo
print("Arquivo criado em:")
print(os.path.abspath("mensagens.csv"))