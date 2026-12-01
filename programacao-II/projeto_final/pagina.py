"""Enunciados gerais do Projeto Final de Programação II.

Parte 1, item 1: crie `projeto_final` com os arquivos `pagina.py` e
`funcoes.py`, além da pasta `pages`. O arquivo principal deve importar
individualmente as funções de `funcoes.py`. O PDF menciona `paginas.py` nesse
item, mas o comando de execução indicado depois usa `pagina.py`.

Parte 2: use Streamlit para criar várias páginas em `pages`, com os arquivos
`1_TEXTOS.py`, `2_MATRIZES.py`, `3_IDADE.py` e `4_LOG.py`. Para iniciar,
execute `streamlit run pagina.py` dentro da pasta `projeto_final`.

A página principal deve exibir o título "Projeto Final", uma foto, nome,
semestre, curso, disciplina e link para Lattes ou LinkedIn. Também deve mostrar
a data e hora completas do acesso e informações do sistema, usando `datetime`
e `os`. As entradas e saídas devem usar funções do Streamlit.
"""

import os
from datetime import datetime
import streamlit as st

from funcoes import grava_log as gravaLog
from funcoes import busca_termo as buscaTermo
from funcoes import conta_termo as contaTermo
from funcoes import conta_vogais_consoantes as contaVogaisConsoantes
from funcoes import gera_array as geraArray
from funcoes import gera_matrix as geraMatrix
from funcoes import soma_media_matriz as somaMediaMatriz
from funcoes import calcula_idade as calculaIdade

st.title("Projeto Final")

st.write("Luan Gustavo Luçolli")

st.image("luan_gustavo_lucolli.png")

st.write("Informações do projeto")
st.write("Nome: Luan Gustavo Luçolli")
st.write("Semestre: 2º semestre")
st.write("Curso: Redes de Computadores")
st.write("Disciplina: Programação II")

linkCurriculo = "https://www.linkedin.com/in/luan-gustavo-lucolli/"
st.write(linkCurriculo)

st.write("Acesso ao sistema")
agora = datetime.now()
st.write("Data e hora: " + agora.strftime("%d/%m/%Y %H:%M:%S"))
st.write("Tipo de sistema: " + os.name)
