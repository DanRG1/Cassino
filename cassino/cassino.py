import streamlit as st
import random
import time

st.set_page_config(page_title="Cassino - Roleta", layout="centered")
simbolos = ['🍒', '⭐', '💎']
girar_roleta = 1
premio_roleta = 30

ss = st.session_state
if 'saldo' not in ss: ss.saldo = 0.0
if 'icones_linha_superior' not in ss: ss.icones_linha_superior = [random.choice(simbolos) for icone in range(3)]
if 'icones_linha_central' not in ss: ss.icones_linha_central = [random.choice(simbolos) for icone in range(3)]
if 'icones_linha_inferior' not in ss: ss.icones_linha_inferior = [random.choice(simbolos) for icone in range(3)]
if 'msg_resultado' not in ss: ss.msg_resultado = ""

st.title("🎰 Cassino - BetJUA 🎰")

c1, c2, c3 = st.columns(3)

saldo_atual = c1.empty()

def atualizar_saldo():

    saldo_atual.metric("💰 Saldo Atual R$", f"{ss.saldo:,.2f}")

atualizar_saldo()

with c2:

    formulario_deposito = st.number_input("💵 Depósito R$", 0.0, step = 1.0, key = "form_deposito")
    if st.button("Depositar"):
        ss.saldo += formulario_deposito
        atualizar_saldo()
        st.success(f"Depósito de R$ {formulario_deposito} realizado com sucesso!")

with c3:

    formulario_saque = st.number_input("💵 Sacar R$", 0.0, step = 1.0, key = "form_saque")
    if st.button("sacar"):
        if formulario_saque <= ss.saldo:
            ss.saldo = ss.saldo - formulario_saque
            atualizar_saldo()
        else:
            st.error("Saldo insuficiente para saque.")

st.divider()

st.code("-                              GIRE A ROLETA                                   -", language = "none")

bloco_roleta = st.container()

with bloco_roleta:
    esquerda, centro, direita = st.columns([11, 8, 8])
    with centro:
        linha_superior_roleta = st.empty()
        linha_central_roleta = st.empty()
        linha_inferior_roleta = st.empty() 


def mostrar_roleta():

    for linha_roleta, icones_aleatorios in [(linha_superior_roleta, ss.icones_linha_superior), 
                                            (linha_central_roleta, ss.icones_linha_central), 
                                            (linha_inferior_roleta, ss.icones_linha_inferior)]: 
                                                                                
        texto = " ".join(icones_aleatorios)
        if linha_roleta is linha_central_roleta:

            linha_roleta.header(texto)
        else:
            linha_roleta.text(texto)

mostrar_roleta()

def girar():

    if ss.saldo < girar_roleta:
        st.error("Saldo insuficiente para girar a roleta.")
        return

    ss.saldo = ss.saldo - girar_roleta
    atualizar_saldo()
    ###### animação da roleta ######
    for frame in range(24):
        # mostra frames temporários (animação)
        linhas_temporarias = [random.choice(simbolos) for icone in range(3)]
        texto = " ".join(linhas_temporarias)
        linha_superior_roleta.text(texto)
        linha_central_roleta.header(texto)
        linha_inferior_roleta.text(texto)
        time.sleep(0.05 + frame * 0.003)

    # Gera o resultado final UMA vez, após a animação
    ss.icones_linha_superior = [random.choice(simbolos) for icone in range(3)]
    ss.icones_linha_central = [random.choice(simbolos) for icone in range(3)]
    ss.icones_linha_inferior = [random.choice(simbolos) for icone in range(3)]
    mostrar_roleta()

    # Avalia resultado final uma vez
    if ss.icones_linha_central[0] == ss.icones_linha_central[1] == ss.icones_linha_central[2]:
        ss.saldo = ss.saldo + premio_roleta
        atualizar_saldo()
        st.balloons()
        ss.msg_resultado = f"🎉 Parabéns! Você ganhou R$ {premio_roleta} com {ss.icones_linha_central[0]} {ss.icones_linha_central[1]} {ss.icones_linha_central[2]}! 🎉"
    else:
        ss.msg_resultado = "😞 Que pena! Tente novamente. 😞"



left, center, right = st.columns([4, 2, 4])
with center:
    st.button("Girar (R$ 1) 🎰", on_click = girar)

resultado = st.empty()
resultado.text(ss.msg_resultado)
