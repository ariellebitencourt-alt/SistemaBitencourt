import streamlit as st

st.title("media escolar")
nome = st.text_input("Nome do aluno")
n1 = st.number_input("Nota 1, 0.0, 10.0")
n2 = st.number_input("Nota 2", 0.0,10.0)
n3 = st.number_input("Nota 3", 0.0, 10.0)

if st.button("C"):
    media = (n1 + n2 + n3) / 3
    st.write("Aluno", nome)
    st.write(f"A média do aluno {nome} é: {media:.2f}")
    if media >= 7:
        st.success("Aluno aprovado")
    elif media >= 5:
        st.warning("Aluno em recuperação")
    else:
        st.error("Aluno reprovado")
