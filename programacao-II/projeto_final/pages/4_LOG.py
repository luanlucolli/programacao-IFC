"""Parte 2 — página BUSCA NO LOG.

Exiba todas as entradas de `prog.log`. Acima delas, apresente um campo de busca
e o botão "Pesquisas". Ao pesquisar uma palavra, mostre as linhas que contêm
essa palavra e a quantidade de linhas encontradas.
"""

import streamlit as st

from funcoes import busca_termo as buscaTermo
from funcoes import conta_termo as contaTermo

st.title("BUSCA NO LOG")

try:
    arquivo = open("prog.log", "r")
    linhas = arquivo.readlines()
    arquivo.close()
except:
    linhas = []

termo = st.text_input("Palavra para pesquisar")

if st.button("Pesquisas"):
    if termo == "":
        st.write("Digite uma palavra para pesquisar.")
    elif len(linhas) == 0:
        st.write("Ainda não existem registros no arquivo de log.")
    else:
        arquivo = open("prog.log", "r")
        linhasEncontradas = buscaTermo(arquivo, termo)
        arquivo.close()
        quantidade = contaTermo(linhas, termo)

        st.write("Resultado da busca")
        st.write("Linhas encontradas: " + str(quantidade))
        if quantidade == 0:
            st.write("Nenhuma linha contém essa palavra.")
        else:
            for linha in linhasEncontradas:
                st.write(linha)

st.write("Todos os registros")
if len(linhas) == 0:
    st.write("O arquivo prog.log ainda não foi criado ou está vazio.")
else:
    for linha in linhas:
        st.write(linha)
