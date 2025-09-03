import streamlit as st 

#st.title("Jornal do fds")




st.markdown(
    '<p style="color:black; font-size:60px;">Jornal do fds</p>',
    unsafe_allow_html=True
)
st.markdown(
    '<p style="color:gray; font-size:20px;">Jornal do fds</p>',
    unsafe_allow_html=True
)    
#st.caption("*Ante senac*")
st.image("https://images3.memedroid.com/images/UPLOADED427/5cc1dfe3d7fd5.jpeg")
st.markdown("**Alunos fizeram frangoi robo para disputar rinha de galo cybernetica, com muito dinheiro envolvido.**")
st.markdown("Vitoria do carangueijo/tanque de guerra.")
st.markdown("obs:os dois animais sairam muito ferido, policia vai atras de entender o caso.")
st.image("https://www.thedailymeal.com/img/gallery/kfcs-famous-buckets-are-getting-a-makeover-for-the-holidays/l-intro-1668454817.jpg")


with st.sidebar:
    botao_imc = st.button("Cauculadora de Imc")

if botao_imc:
    st.switch_page("pages/cauculadora-imc.py")



#st.video("C:\Users\Aluno_Programador3\Desktop\Estudo-PYTHON3\davi-brito-davi-brito-sensualiza-no-banho.gif")



#temas
#[theme]
#base="light"
