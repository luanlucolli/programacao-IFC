"""Projeto Final de Programação II — Parte 1."""

from random import randint
from datetime import datetime

def grava_log(mensagem):
    """Parte 1, item 2a: recebe uma mensagem e grava em `prog.log` no formato
    `timestamp | mensagem`.

    Parte 2, item 5: ao pressionar "Enviar" em um exercício, registra sua
    identificação em `prog.log`. O exemplo usa `grava_log("TEXTOS")` e uma
    linha como `dd/mm/YYYY HH:mm:ss - TEXTOS`.

    O PDF apresenta separadores diferentes entre as Partes 1 e 2.
    """
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    arquivo = open("prog.log", "a")
    arquivo.write(timestamp + " - " + mensagem + "\n")
    arquivo.close()


def busca_termo(arquivo, termo):
    """Parte 1, item 2b: recebe um arquivo para leitura e um termo de busca.

    Retorna uma lista com as linhas do arquivo onde o termo é encontrado.
    """
    linhas = arquivo.readlines()
    linhasComTermo = []

    for i in linhas:
        if termo in i:
            linhasComTermo.append(i)

    return linhasComTermo


def conta_termo(frases, termo):
    """Parte 1, item 2c: recebe uma lista de frases e um termo de busca.

    Retorna a quantidade de frases em que o termo ocorre.
    """
    frasesComTermo = 0
    for i in frases:
        if termo in i:
            frasesComTermo += 1

    return frasesComTermo


def conta_vogais_consoantes(frase):
    """Parte 1, item 2d: recebe uma frase e retorna as quantidades de vogais,
    consoantes, numerais e caracteres especiais.
    """
    vogais = 0
    consoantes = 0
    numerais = 0
    caracteresEspeciais = 0

    for caractere in frase.lower():
        if caractere in "aeiouáàâãéêíóôõúü":
            vogais += 1
        elif caractere in "bcdfghjklmnpqrstvwxyzç":
            consoantes += 1
        elif caractere in "0123456789":
            numerais += 1
        else:
            caracteresEspeciais += 1

    return vogais, consoantes, numerais, caracteresEspeciais


def gera_array(tamanho, valorInicial, valorFinal):
    """Parte 1, item 2e: recebe tamanho, valor inicial e valor final.

    Retorna uma lista com o tamanho indicado de números aleatórios entre os
    valores inicial e final, usando list comprehension.
    """
    return [randint(valorInicial, valorFinal) for i in range(tamanho)]


def gera_matrix(linhas, colunas):
    """Parte 1, item 2f: recebe o número de linhas e colunas da matriz.

    Retorna uma matriz de números aleatórios entre 100 e 999, usando
    `gera_array` para gerar e adicionar as linhas.
    """
    matriz = []

    for i in range(linhas):
        matriz.append(gera_array(colunas, 100, 999))

    return matriz


def soma_media_matriz(matriz):
    """Parte 1, item 2g: recebe uma matriz e retorna a soma e a média de todos
    os elementos dela.
    """
    soma = 0
    qtdElementos = 0
    media = 0

    for i in matriz:
        for j in i:
            soma += j
            qtdElementos += 1

    if qtdElementos > 0:
        media = soma / qtdElementos

    return soma, media


def calcula_idade(dataNasc):
    """Parte 1, item 2h: recebe a data de nascimento como texto no formato
    dia/mês/ano, converte-a para `datetime` e retorna a idade em anos e meses
    como texto.
    """
    try:
        nascimento = datetime.strptime(dataNasc, "%d/%m/%Y").date()

    except:
        return "Data inválida. Use o formato dd/mm/aaaa."

    else:
        hoje = datetime.now().date()

        if nascimento > hoje:
            return "A data não pode estar no futuro."

        anos = hoje.year - nascimento.year
        meses = hoje.month - nascimento.month

        if hoje.day < nascimento.day:
            meses -= 1

        if meses < 0:
            anos -= 1
            meses += 12

        return f"{anos} anos e {meses} meses"
