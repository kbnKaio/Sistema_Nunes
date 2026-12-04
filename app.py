import streamlit as st

aba1, aba2 = st.tabs(["Atividade 1: Média Escolar", "Atividades 2 e 3: Dados do Estudante"])

with aba1:
    st.title("Média Escolar")

    nome_aluno = st.text_input("Nome do aluno")
    n1 = st.number_input("Nota 1", min_value=0.0, max_value=10.0)
    n2 = st.number_input("Nota 2", min_value=0.0, max_value=10.0)
    n3 = st.number_input("Nota 3", min_value=0.0, max_value=10.0)

    if st.button("Calcular média"):
        media = (n1 + n2 + n3) / 3
        st.write("Aluno:", nome_aluno)
        st.write(f"Média: {media:.2f}")
        
        if media >= 7:
            st.success("Aprovado")
        elif media >= 4:
            st.warning("Recuperação")
        else:
            st.error("Reprovado")

with aba2:
    st.title("Minha primeira aplicação")

    nome_estudante = st.text_input("Digite seu nome:")
    if nome_estudante:
        st.write("Olá,", nome_estudante)

    idade = st.number_input("Digite sua idade:", min_value=0, max_value=120)

    curso = st.selectbox(
        "Escolha seu curso:",
        ["Informática", "Agricultura", "Administração"]
    )

    if st.button("Exibir dados"):
        st.write("Nome:", nome_estudante)
        st.write("Idade:", idade)
        st.write("Curso:", curso)
        
        if idade < 18:
            st.write("Você é menor de idade")
        else:
            st.write("Você é maior de idade")