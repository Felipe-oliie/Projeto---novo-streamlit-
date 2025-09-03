import streamlit as st



def calculadora_imc(peso,altura):
    return peso / (altura**2)


def tabela_imc(imc):
    if imc >= 40:
        return ("gordão da xj")
    elif imc >= 39.9:
        return ("chupeta de baleia")
    elif imc >= 34.9:
        return (" gordin")
    elif imc >= 29.9:
        return ("pessoa")
    elif imc >= 24.9:
        return ("magrela")
    else:
        return ("Cassa rato")

st.title("Calculadora IMC")
altura = st.number_input("Digite sua altura",min_value=1.0,max_value=2.8)
peso = st.number_input("Digite o seu peso:",min_value=10.0,max_value=350.0)
btn_imc = st.button("Calcular IMC")


if btn_imc:
    imc = calculadora_imc(peso,altura)
    categoria = tabela_imc(imc)
    st.success(f"Oseu IMC é:{imc:.2f}")
    st.info(f"A sua categoria é {categoria}")

imc = calculadora_imc(peso,altura)
categoria = tabela_imc(imc)


