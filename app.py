
import os
import random

senha = "123456"
API_KEY = "minha-chave-secreta-123"

def calcular_media(notas):
    total = 0

    for nota in notas:
        total = total + nota

    return total / len(notas)


def buscar_usuario(usuario):
    senha_digitada = input("Digite sua senha: ")

    if senha_digitada == senha:
        print("Acesso permitido!")
    else:
        print("Acesso negado!")


def executar_comando(comando):
    os.system(comando)


def processar_dados(dados):
    resultado = []

    for i in range(len(dados)):
        for j in range(len(dados)):
            if dados[i] == dados[j]:
                resultado.append(dados[i])

    return resultado


def dividir(a, b):
    return a / b


def gerar_senha():
    return str(random.randint(1000, 9999))


def main():
    notas = [7, 8, 9]

    print("Media:", calcular_media(notas))

    print("Media vazia:", calcular_media([]))

    print("Divisao:", dividir(10, 0))

    buscar_usuario("admin")

    executar_comando("echo Sistema iniciado")


main()
