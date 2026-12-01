"""Parte 2 — página TEXTOS.

Solicite um caminho para um arquivo do sistema operacional, leia o arquivo e
mostre as quantidades de vogais, consoantes, numerais e caracteres especiais.
As entradas e saídas devem usar funções do Streamlit. Ao pressionar "Enviar",
registre `TEXTOS` no log chamando `grava_log("TEXTOS")`.
"""

import streamlit as st

from funcoes import grava_log as gravaLog
from funcoes import conta_vogais_consoantes as contaVogaisConsoantes

st.title("TEXTOS")
st.write("Informe o caminho de um arquivo de texto do computador.")

caminho = st.text_input("Caminho do arquivo")

if st.button("Enviar"):
    gravaLog("TEXTOS")

    if caminho == "":
        st.write("Informe o caminho de um arquivo.")
    else:
        try:
            arquivo = open(caminho, "r")
            texto = arquivo.read()
            arquivo.close()
        except:
            st.write("Não foi possível abrir esse arquivo. Confira o caminho informado.")
        else:
            vogais, consoantes, numerais, especiais = contaVogaisConsoantes(texto)
            st.write("Resultado")
            st.write("Vogais: " + str(vogais))
            st.write("Consoantes: " + str(consoantes))
            st.write("Numerais: " + str(numerais))
            st.write("Caracteres especiais: " + str(especiais))
