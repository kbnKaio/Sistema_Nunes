import streamlit as st

# Título principal e apresentação pessoal
st.title("Portfólio Pessoal - Kaio Nunes")
st.write("Bem-vindo ao meu portfólio web! Aqui você vai conhecer um pouco sobre a minha trajetória, estudos e interesses.")

st.header("Sobre mim")
st.write("Olá! Meu nome é Kaio e sou estudante do curso técnico em Informática no Instituto Federal (IF).")
st.write("Sinceramente, não sou muito bom em programação, mas estar no IF me ajudou muito e me fez evoluir bastante.")
st.write("Durante o curso, aprendi muita coisa importante sobre tecnologia, lógica e como os sistemas funcionam na prática.")
st.write("Apesar de todo o conhecimento que adquiri aqui, não pretendo seguir carreira na área de informática.")
st.write("Meu verdadeiro sonho é trabalhar na gastronomia e me tornar um grande chef de cozinha.")

st.image("foto.jpeg", caption="Estudante de Informática", width=250)

st.divider()

# Seção de informações acadêmicas
st.header("Minha formação")
st.write("**Curso:** Técnico em Informática")
st.write("**Instituição de ensino:** Instituto Federal de Mato Grosso do Sul (IFMS)")
st.write("**Período:** Cursando o 2º ano / semestre atual")

st.write("**Disciplinas favoritas:**")
st.write("- Sociologia")
st.write("- Automação")
st.write("- Biologia")

st.divider()

# Seção de habilidades, hobbies e interesses
st.header("Minhas habilidades")
st.write("**Habilidades e conhecimentos:**")
st.write("- Sou bom resolvendo problemas de lógica. ")
st.write("- Ótimo conselheiro")
st.write("- Sou bonito")


st.write("**Meus hobbies:**")
st.write("1. Cozinhar")
st.write("2. Pedalar")
st.write("3. Ouvir música e assistir séries")

st.write("**Área de atuação desejada:**")
st.write("Como mencionei antes, meu objetivo profissional é seguir na área de Gastronomia para me tornar chef de cozinha, mas quero usar a tecnologia e a organização que aprendi no IF para gerenciar melhor minha futura cozinha ou restaurante.")

st.divider()

# Formulário interativo para registrar e validar dados do visitante
st.header("Conheça o visitante")
nome_visitante = st.text_input("Digite o seu nome:")
idade_visitante = st.number_input("Digite a sua idade:", min_value=0, max_value=120, step=1)
curso_interesse = st.selectbox(
    "Selecione um curso de interesse:",
    ["Técnico em Informática", "Desenvolvimento de Sistemas", "Redes de Computadores", "Engenharia de Software"]
)
mensagem_visitante = st.text_area("Deixe uma mensagem:")

if st.button("Exibir informações"):
    if nome_visitante:
        st.success("Informações registradas com sucesso!")
        st.write(f"**Nome:** {nome_visitante}")
        st.write(f"**Idade:** {idade_visitante} anos")
        st.write(f"**Curso de interesse:** {curso_interesse}")
        st.write(f"**Mensagem:** {mensagem_visitante if mensagem_visitante else 'Nenhuma mensagem digitada.'}")
        
        if idade_visitante >= 18:
            st.info("Status: Você é maior de idade.")
        else:
            st.warning("Status: Você é menor de idade.")
    else:
        st.error("Por favor, digite o seu nome antes de exibir as informações.")

st.divider()

# Calculadora interativa com proteção contra divisão por zero
st.header("Calculadora")
numero_1 = st.number_input("Digite o primeiro número:", value=0.0)
numero_2 = st.number_input("Digite o segundo número:", value=0.0)
operacao = st.selectbox(
    "Escolha a operação matemática:",
    ["Adição (+)", "Subtração (-)", "Multiplicação (*)", "Divisão (/)"]
)

if st.button("Calcular"):
    if operacao == "Adição (+)":
        resultado = numero_1 + numero_2
        st.success(f"Resultado da adição: {resultado}")
    elif operacao == "Subtração (-)":
        resultado = numero_1 - numero_2
        st.success(f"Resultado da subtração: {resultado}")
    elif operacao == "Multiplicação (*)":
        resultado = numero_1 * numero_2
        st.success(f"Resultado da multiplicação: {resultado}")
    elif operacao == "Divisão (/)":
        if numero_2 == 0:
            st.error("Erro: Não é possível dividir por zero! Digite um segundo número diferente de zero.")
        else:
            resultado = numero_1 / numero_2
            st.success(f"Resultado da divisão: {resultado}")
