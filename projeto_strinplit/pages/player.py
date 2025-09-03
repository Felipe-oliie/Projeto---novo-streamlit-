import streamlit as st
import requests 

st.title("diofy - seu app de musica")
st.caption("Criado com streamlit ")

id_selecionado = st.number_input("digite a musica desejada",min_value=0,max_value=1000)
botao_buscar = st.button("pesquisar musica")
 
if botao_buscar:
    resposta = requests.get(f"http://127.0.0.1:5000/musicas/{id_selecionado}")

    if resposta.status_code == 204:
        st.title("musica não encontrada")
    
    elif resposta.ok:
        dados = resposta.json()
        st.write(dados)
        st.title(dados["titulo"])
        st.title(dados["artista"])
        st.video(f"{dados['link']}")
    
 