import streamlit as st
import random
import pandas as pd

# ============================================================
# ⚡ SUPER SHOW DA ENERGIA: PAINEL VISUAL E GRÁFICOS
# ============================================================

st.set_page_config(
    page_title="Super Show da Energia",
    page_icon="⚡",
    layout="centered"
)

# Estilização visual limpa e elegante via CSS customizado
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
        height: 3em;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ff4b4b;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Inicialização do Estado da Sessão
if "iniciado" not in st.session_state:
    st.session_state.iniciado = False
    st.session_state.bateria_maxima = 25.0
    st.session_state.bateria = 16.0
    st.session_state.modo_jogo = "Médio"
    st.session_state.indice_atual = 0
    st.session_state.historico_bateria = []
    st.session_state.desafios_partida = []
    st.session_state.jogo_acabou = False
    st.session_state.vitoria = False

# Banco completo de desafios cotidianos
BANCO_DESAFIOS = [
    {
        "titulo": "🌅 DESAFIO DA MANHÃ: O DESPERTAR GELADO",
        "situacao": "O despertador toca às 6h numa manhã fria. O corpo pede cama e o chuveiro elétrico está logo ali.",
        "pergunta": "Como vai ser o seu ritual de despertar?",
        "opcoes": [
            {"letra": "A", "texto": "Chuveiro fervendo por 20 minutos + secador de cabelo no talo.", "custo": 5.2, "impacto": "🔴 Luxo pesado! O termômetro despenca."},
            {"letra": "B", "texto": "Banho rápido de 5 minutos com água morna e cabelo natural.", "custo": 1.8, "impacto": "🟢 Equilibrado e sustentável."},
            {"letra": "C", "texto": "Pular o banho quente e lavar só o rosto com água fria para despertar.", "custo": 0.2, "impacto": "🟢 Economia máxima de energia."}
        ]
    },
    {
        "titulo": "🍳 DESAFIO DA COZINHA: O CAFÉ DA MANHÃ COMPLETO",
        "situacao": "A fome aperta antes de sair de casa. Dá tempo de preparar um café reforçado na cozinha.",
        "pergunta": "Qual será a sua estratégia para o fogão e eletros?",
        "opcoes": [
            {"letra": "A", "texto": "Ligar forno elétrico para assar pão de queijo + sanduicheira + cafeteira.", "custo": 4.5, "impacto": "🔴 Gastança alta logo cedo no termômetro."},
            {"letra": "B", "texto": "Usar apenas o fogão a gás convencional e esquentar água na chaleira simples.", "custo": 0.8, "impacto": "🟢 Ótima escolha, poupa a bateria da casa."},
            {"letra": "C", "texto": "Comer frutas e pão com manteiga sem usar nenhum eletrodoméstico.", "custo": 0.1, "impacto": "🟢 Zero impacto energético!"}
        ]
    },
    {
        "titulo": "🚗 DESAFIO DE SAÍDA: O TRANSPORTE PARA O TRABALHO/ESCOLA",
        "situacao": "Chegou a hora de sair para cumprir os compromissos do dia na rua.",
        "pergunta": "Como você prefere se deslocar hoje?",
        "opcoes": [
            {"letra": "A", "texto": "Ir sozinho de carro elétrico particular com ar-condicionado ligado.", "custo": 4.0, "impacto": "🔴 Conforto individual que suga a bateria."},
            {"letra": "B", "texto": "Dividir carona solidária com vizinhos ou colegas.", "custo": 1.5, "impacto": "🟡 Moderado e eficiente em grupo."},
            {"letra": "C", "texto": "Ir de bicicleta ou caminhando bem agasalhado.", "custo": 0.1, "impacto": "🟢 Sustentabilidade absoluta e saudável."}
        ]
    },
    {
        "titulo": "☀️ DESAFIO DO MEIO-DIA: O CALOR SURPRESA",
        "situacao": "O sol abriu de última hora, a temperatura disparou e o escritório/sala virou uma fornalha.",
        "pergunta": "Como combater o calor escaldante?",
        "opcoes": [
            {"letra": "A", "texto": "Ligar o ar-condicionado central em temperatura máxima no cômodo inteiro.", "custo": 5.0, "impacto": "🔴 Alerta vermelho aceso no termômetro!"},
            {"letra": "B", "texto": "Distribuir ventiladores portáteis nos pontos estratégicos.", "custo": 1.6, "impacto": "🟡 Escolha equilibrada para refrescar."},
            {"letra": "C", "texto": "Abrir todas as janelas cruzando o vento e usar um leque.", "custo": 0.0, "impacto": "🟢 Solução natural com custo zero."}
        ]
    },
    {
        "titulo": "🍲 DESAFIO DO ALMOÇO: A REFEIÇÃO PRINCIPAL",
        "situacao": "Hora do almoço em família. A comida de ontem está na geladeira e precisa ser reaquecida.",
        "pergunta": "Qual é a sua escolha de preparo na cozinha?",
        "opcoes": [
            {"letra": "A", "texto": "Forno elétrico ligado por 45 minutos para gratinar a lasanha.", "custo": 4.8, "impacto": "🔴 O termômetro despenca perigosamente."},
            {"letra": "B", "texto": "Micro-ondas em potência alta para pratos individuais rápidos.", "custo": 1.8, "impacto": "🟡 Rápido e de impacto moderado."},
            {"letra": "C", "texto": "Esquentar tudo na panela direto no fogão a gás.", "custo": 0.3, "impacto": "🟢 Preserva a bateria elétrica perfeitamente."}
        ]
    }
]

st.title("⚡ Super Show da Energia")
st.markdown("##### *Painel Interativo de Gestão de Recursos e Impacto Cotidiano*")
st.markdown("---")

# TELA 1: SELEÇÃO DE NÍVEIS (HEAD MODES)
if not st.session_state.iniciado:
    st.subheader("🎯 Selecione o Modo de Desafio (Head Level):")
    st.write("Cada modo define a capacidade inicial de armazenamento do sistema energético da casa:")

    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🟢 MODO FÁCIL (20.0 kWh)", key="facil"):
            st.session_state.bateria = 20.0
            st.session_state.bateria_maxima = 20.0
            st.session_state.modo_jogo = "Fácil"
            st.session_state.iniciado = True
            st.session_state.desafios_partida = random.sample(BANCO_DESAFIOS, 3)
            st.session_state.historico_bateria = [st.session_state.bateria]
            st.rerun()

        if st.button("🟠 MODO DIFÍCIL (12.0 kWh)", key="dificil"):
            st.session_state.bateria = 12.0
            st.session_state.bateria_maxima = 12.0
            st.session_state.modo_jogo = "Difícil"
            st.session_state.iniciado = True
            st.session_state.desafios_partida = random.sample(BANCO_DESAFIOS, 3)
            st.session_state.historico_bateria = [st.session_state.bateria]
            st.rerun()

    with col2:
        if st.button("🟡 MODO MÉDIO (16.0 kWh)", key="medio"):
            st.session_state.bateria = 16.0
            st.session_state.bateria_maxima = 16.0
            st.session_state.modo_jogo = "Médio"
            st.session_state.iniciado = True
            st.session_state.desafios_partida = random.sample(BANCO_DESAFIOS, 3)
            st.session_state.historico_bateria = [st.session_state.bateria]
            st.rerun()

        if st.button("🔥 MODO HARDCORE (9.0 kWh)", key="hardcore"):
            st.session_state.bateria = 9.0
            st.session_state.bateria_maxima = 9.0
            st.session_state.modo_jogo = "Hardcore"
            st.session_state.iniciado = True
            st.session_state.desafios_partida = random.sample(BANCO_DESAFIOS, 3)
            st.session_state.historico_bateria = [st.session_state.bateria]
            st.rerun()

# TELA 2: FLUXO DE JOGO E GRÁFICOS DE NÍVEL
elif not st.session_state.jogo_acabou:
    # Métricas visuais no topo
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.metric(label="⚙️ Modo Ativo", value=st.session_state.modo_jogo)
    with col_m2:
        st.metric(label="⚡ Carga Atual da Bateria", value=f"{st.session_state.bateria:.1f} kWh", delta=f"Máx: {st.session_state.bateria_maxima} kWh")

    # Barra de progresso clara para quem não entende de energia
    porcentagem = max(0.0, min(1.0, st.session_state.bateria / st.session_state.bateria_maxima))
    st.progress(porcentagem, text="Nível de Saúde do Sistema Energético")

    # 📊 GRÁFICO VISUAL DE NÍVEL EM TEMPO REAL
    st.markdown("#### 📈 Gráfico de Variação de Nível Energético")
    df_grafico = pd.DataFrame({
        "Passo do Jogo": [f"Etapa {i}" for i in range(len(st.session_state.historico_bateria))],
        "Bateria (kWh)": st.session_state.historico_bateria
    }).set_index("Passo do Jogo")
    
    st.line_chart(df_grafico, color="#ff4b4b", height=200)

    # Exibição do Desafio Atual
    idx = st.session_state.indice_atual
    desafio = st.session_state.desafios_partida[idx]

    st.markdown("---")
    st.markdown(f"### 🎯 {desafio['titulo']}")
    st.info(desafio['situacao'])
    st.write(f"**{desafio['pergunta']}**")

    # Botões de escolha elegantes
    for op in desafio['opcoes']:
        rotulo_botao = f"[{op['letra']}] {op['texto']}  |  Gasto: -{op['custo']} kWh ({op['impacto']})"
        if st.button(rotulo_botao, key=f"opcao_{idx}_{op['letra']}"):
            st.session_state.bateria -= op['custo']
            
            if st.session_state.bateria <= 0:
                st.session_state.bateria = 0.0
                st.session_state.historico_bateria.append(st.session_state.bateria)
                st.session_state.jogo_acabou = True
                st.session_state.vitoria = False
                st.rerun()
            
            st.session_state.historico_bateria.append(st.session_state.bateria)
            st.session_state.indice_atual += 1

            if st.session_state.indice_atual >= len(st.session_state.desafios_partida):
                st.session_state.jogo_acabou = True
                st.session_state.vitoria = True
            
            st.rerun()

# TELA 3: RESULTADO FINAL E GRÁFICO COMPARATIVO
else:
    st.subheader("🏁 Relatório Final de Desempenho do Participante")
    
    porcentagem = max(0.0, min(1.0, st.session_state.bateria / st.session_state.bateria_maxima))
    st.progress(porcentagem, text="Nível Final do Sistema")

    # Gráfico completo da partida
    df_final = pd.DataFrame({
        "Passo do Jogo": [f"Etapa {i}" for i in range(len(st.session_state.historico_bateria))],
        "Bateria (kWh)": st.session_state.historico_bateria
    }).set_index("Passo do Jogo")
    
    st.line_chart(df_final, color="#00cc66", height=220)

    if st.session_state.vitoria:
        st.success("🏆 **APROVADO COM SUCESSO!** O participante demonstrou excelente consciência no gerenciamento energético, mantendo o nível estável até o final.")
    else:
        st.error("💥 **APAGÃO TOTAL!** O consumo ultrapassou o limite do nível de bateria e o sistema caiu. Ótimo exemplo prático para debater economia!")

    st.markdown("---")
    if st.button("🔄 Reiniciar Painel / Novo Participante"):
        st.session_state.iniciado = False
        st.session_state.jogo_acabou = False
        st.session_state.indice_atual = 0
        st.session_state.historico_bateria = []
        st.rerun()
