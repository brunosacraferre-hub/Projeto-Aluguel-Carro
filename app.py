import streamlit as st
from datetime import datetime

st.image("logo.png")
st.sidebar.title("Locadora de veículos")
carro = st.sidebar.selectbox("Seleciona o seu veículo: ", ["Fusca" , "Tiguan", "Golf" , "Opala" ])
valores_diárias = {"Fusca":250.0, "Tiguan":700.0, "Golf":800.0, "Opala": 2000.0}

st.title(f"Carro selecionado: {carro}")
st.image(f"{carro}.png", width=500)
valor_diária = valores_diárias[carro]

data_inicio = st.datetime_input("Selecione o dia da retirada", datetime.now())
data_final = st.datetime_input("Selecione o dia da devolução", data_inicio.now())

if st.button("Calcular"):
    dias = (data_final - data_inicio).days
    valor_total = valor_diária * dias
    st.subheader(f"Alugando o {carro} por {dias}, o preço será: ")
    