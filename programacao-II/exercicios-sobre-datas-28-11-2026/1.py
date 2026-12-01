from datetime import datetime
import locale

locale.setlocale(locale.LC_ALL, "pt_BR.UTF-8")

"""Faça um programa em python e:
1 - crie uma variável dt1 que receba como objeto datetime.date a data 12/11/202. Depois imprima na tela em separado o dia, o mês, o ano e  dia da semana.
"""

dt1 = datetime.strptime("12/11/2021", "%d/%m/%Y").date()

print("Dia:", dt1.day)
print("Mês:", dt1.month)
print("Ano:", dt1.year)
print("Dia da semana:", dt1.strftime("%A"))

"""2 - crie outra variável dt2 que receba como objeto datetime.date a data 25/12/2026. Mude a data dt1 para que receba a data atual (.today()). Crie uma terceira variável dt3 que receba o resultado da subtração de dt2 por dt1. Imprima na tela quantos dias faltam para o Natal."""

dt2 = datetime.strptime("25/12/2026", "%d/%m/%Y").date()

dt1 = datetime.today().date()

dt3 = dt2 - dt1

print(f"Faltam {dt3.days} dias para o natal")

"""3 - Crie uma variável tm1 que receba como objeto datetime.time a hora 13:15:17. Depois imprima na tela em separado a hora, minuto e segundo."""

tm1 = datetime.strptime("13:15:17", "%H:%M:%S").time()

print(tm1.hour)
print(tm1.minute)
print(tm1.second)

"""4 - Crie outra variável tm2 que receba como objeto datetime.time a hora 21:22:23. Depois imprima na tela a subtração entre essas horas (se for possível)"""
tm2 = datetime.strptime("21:22:23", "%H:%M:%S").time()

try:
    print(tm2 - tm1)
except:
    print("Não é possível subtrair diretamente objetos datetime.time.")

"""5 - Converta a string "20/12/2026" para um objeto datetime.datetime. Imprima na tela  em separado o dia, o mês, o ano e  dia da semana."""

dataConvertida = datetime.strptime("20/12/2026", "%d/%m/%Y")

print(dataConvertida.day)
print(dataConvertida.month)
print(dataConvertida.year)
print(dataConvertida.strftime("%A"))

"""6 - Solicite ao usuário que forneça uma data no formato "20/12/2026" e converta (strptime) esta string em um formato datetime. Imprima na tela em separado o dia, o mês, o ano, dia da semana, hora, minuto e segundo."""
data = input("insira uma data no formato 20/12/2026: ")
dataConvertida = datetime.strptime(data, "%d/%m/%Y")

print(dataConvertida.day)
print(dataConvertida.month)
print(dataConvertida.year)
print(dataConvertida.strftime("%A"))
print(dataConvertida.hour)
print(dataConvertida.minute)
print(dataConvertida.second)

"""7 - Capture a data e hora atual (.now()) e converta esse formato datetime para uma string (strftime), imprimindo na tela a data por extenso (exemplo: quinta-feira, 12 de novembro de 2026)."""
agora = datetime.now()
print(agora.strftime("%A, %d de %M de %Y"))  # FALTA PLACEHOLDER CORRETO MES

"""Continuando do programa anterior:
1 - crie um arquivo registro.log (com a opção "a") e registre nele somente a data e hora local capturada no item 7 do exercício anterior."""
arquivo = open("registro.log", "a")
arquivo.write(agora.strftime("%d/%m/%Y %H:%M:%S"))
arquivo.close()

"""2 - crie um arquivo novo (opção "w") e grave nele (write()) 10 vezes a linha "Olá, esta é a linha [01,02,03 etc.] apenas para teste." (não esqueça de fazer a quebra de linha)."""
arquivo = open("teste.log", "w")
for i in range(10):
    arquivo.write(f"Olá, esta é a linha {i+1} apenas para teste.\n")
arquivo.close()

"""3 - Abra esse arquivo em modo leitura, e imprima seu conteúdo na tela (read() )"""
arquivo = open("teste.log", "r")
print(arquivo.read())
arquivo.close()

"""4 - Abra o arquivo novamente, em modo leitura, mas transforme seu contúdo em um array (readlines()) e feche o arquivo."""
arquivo = open("teste.log", "r")
arrayTeste = arquivo.readlines()
arquivo.close()

"""5 - Imprima na tela somente as linhas impares (lembre-se que o array começa com 0 e as linhas começam em 1)"""
for i in range(len(arrayTeste)):
    if i % 2 == 0:
        print(arrayTeste[i])
