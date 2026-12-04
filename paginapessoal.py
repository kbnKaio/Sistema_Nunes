import streamlit as st

st.title("Meu Site Pessoal")
st.write("Bem-vindo à minha primeira página Web!")

st.header("Sobre mim")
st.write("Meu nome é Kaio.")
st.write("Sou estudante de Informática.")


st.header("Meus Hobbies")
st.write("1. Pedalar")
st.write("2. Cozinhar")
st.write("3. Ouvir música e assistir séries")

st.header("Minha imagem")
st.image("foto.jpeg", width=250)

st.header("Interatividade")
nome = st.text_input("Qual é o seu nome?")
if nome:
    st.write("Olá,", nome)

idade = st.number_input("Digite sua idade:", min_value=0, max_value=120, step=1)
if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você é maior de idade!")
    else:
        st.warning("Você é menor de idade!")

st.header("Entre em contato")
mensagem = st.text_area("Digite sua mensagem:")
if st.button("Enviar mensagem"):
    if mensagem:
        st.success("Mensagem registrada na página!")
        st.write("Mensagem:", mensagem)
    else:
        st.warning("Digite uma mensagem antes de enviar.")
