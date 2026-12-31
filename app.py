
import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

try:
    OPENROUTER_API_KEY = st.secrets.get(
        "OPENROUTER_API_KEY",
        os.getenv("OPENROUTER_API_KEY")
    )
    OPENROUTER_MODEL = st.secrets.get(
        "OPENROUTER_MODEL",
        os.getenv("OPENROUTER_MODEL", "openrouter/free")
    )
except Exception:
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

headers = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json"
}
# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. TÍTULO
# ==========================================

st.title("📊 Data Pilot - Dashboard de Vendas")
st.write("Análise de desempenho das vendas.")

# ==========================================
# FUNÇÕES DE CÁLCULO
# ==========================================

def calcular_receita(dataframe):
    pedidos = dataframe[dataframe["status"] == "concluido"]
    return float(pedidos["receita"].sum())


def contar_pedidos(dataframe):
    pedidos = dataframe[dataframe["status"] == "concluido"]
    return int(pedidos["pedido_id"].nunique())


def calcular_ticket_medio(dataframe):
    pedidos = dataframe[dataframe["status"] == "concluido"]
    total_pedidos = pedidos["pedido_id"].nunique()

    if total_pedidos == 0:
        return 0

    return float(pedidos["receita"].sum() / total_pedidos)


def contar_clientes_unicos(dataframe):
    pedidos = dataframe[dataframe["status"] == "concluido"]
    return int(pedidos["cliente_id"].nunique())


def calcular_taxa_cancelamento(dataframe):
    total_pedidos = dataframe["pedido_id"].nunique()

    cancelados = dataframe[
        dataframe["status"] == "cancelado"
    ]["pedido_id"].nunique()

    if total_pedidos == 0:
        return 0

    return float((cancelados / total_pedidos) * 100)

# ==========================================
# FERRAMENTAS DISPONÍVEIS
# ==========================================

funcoes_disponiveis = {
    "calcular_receita": calcular_receita,
    "contar_pedidos": contar_pedidos,
    "calcular_ticket_medio": calcular_ticket_medio,
    "contar_clientes_unicos": contar_clientes_unicos,
    "calcular_taxa_cancelamento": calcular_taxa_cancelamento
}

# ==========================================
# DESCRIÇÃO DAS FERRAMENTAS PARA A IA
# ==========================================

ferramentas = [
    {
        "nome": "calcular_receita",
        "descricao": "Calcula a receita total dos pedidos concluídos.",
        "parametros": []
    },
    {
        "nome": "contar_pedidos",
        "descricao": "Conta a quantidade de pedidos concluídos.",
        "parametros": []
    },
    {
        "nome": "calcular_ticket_medio",
        "descricao": "Calcula o valor médio dos pedidos concluídos.",
        "parametros": []
    },
    {
        "nome": "contar_clientes_unicos",
        "descricao": "Conta a quantidade de clientes únicos com pedidos concluídos.",
        "parametros": []
    },
    {
        "nome": "calcular_taxa_cancelamento",
        "descricao": "Calcula o percentual de pedidos cancelados.",
        "parametros": []
    }
]

# ==========================================
# IDENTIFICAR FERRAMENTA ESCOLHIDA PELA IA
# ==========================================

def identificar_ferramenta(resposta_ia):
    texto = resposta_ia.strip().lower()

    for nome in funcoes_disponiveis:
        if nome.lower() in texto:
            return nome

    aliases = {
        "calcular_clientes_unicos": "contar_clientes_unicos"
    }

    for alias, nome_correto in aliases.items():
        if alias in texto:
            return nome_correto

    return None

# ==========================================
# EXECUTAR FERRAMENTA
# ==========================================

def executar_ferramenta(nome_ferramenta, dataframe):
    if nome_ferramenta not in funcoes_disponiveis:
        return None

    funcao = funcoes_disponiveis[nome_ferramenta]

    resultado = funcao(dataframe)

    return resultado

# ==========================================
# CONECTAR COM A IA
# ==========================================

def consultar_ia(pergunta):

    if not OPENROUTER_API_KEY:
        return None

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é o assistente do Data Pilot, um dashboard de vendas. "
                "Analise a pergunta do usuário e escolha a ferramenta mais adequada. "
                "As ferramentas disponíveis são: "
                + str(ferramentas)
                + ". Responda somente com o nome exato da ferramenta escolhida. "
                "Não faça cálculos."
            )
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]

    resposta = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json={
            "model": OPENROUTER_MODEL,
            "messages": mensagens,
            "temperature": 0
        },
        timeout=60
    )

    resposta.raise_for_status()

    return resposta.json()["choices"][0]["message"]["content"]

# ==========================================
# PROCESSAR PERGUNTA DO USUÁRIO
# ==========================================

def processar_pergunta(pergunta, dataframe):

    try:
        resposta_ia = consultar_ia(pergunta)

        if not resposta_ia:
            return "Não foi possível consultar a IA. Verifique sua chave."

        nome_ferramenta = identificar_ferramenta(resposta_ia)

        if not nome_ferramenta:
            return "Não consegui identificar a ferramenta adequada."

        resultado = executar_ferramenta(
            nome_ferramenta,
            dataframe
        )

        mensagens = [
            {
                "role": "system",
                "content": (
                    "Você é o assistente do Data Pilot. "
                    "Explique os resultados de forma simples e objetiva. "
                    "A receita corresponde somente aos pedidos concluídos. "
                    "Use exclusivamente o resultado calculado pelo Python. "
                    "Não invente informações."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Pergunta: {pergunta}\n"
                    f"Ferramenta utilizada: {nome_ferramenta}\n"
                    f"Resultado calculado pelo Python: {resultado}"
                )
            }
        ]

        resposta = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json={
                "model": OPENROUTER_MODEL,
                "messages": mensagens,
                "temperature": 0.3
            },
            timeout=60
        )

        resposta.raise_for_status()

        return resposta.json()["choices"][0]["message"]["content"]

    except Exception as erro:
        return f"Ocorreu um erro ao consultar a IA: {erro}"






# ==========================================
# 3. CARREGAMENTO DOS DADOS
# ==========================================

df = pd.read_csv(
    "sales_clean.csv",
    sep=";",
    decimal=",",
    parse_dates=["data"]
)

# ==========================================
# 4. FILTRO POR CATEGORIA
# ==========================================

categorias = ["Todas"] + sorted(
    df["categoria"].dropna().unique().tolist()
)

categoria_selecionada = st.sidebar.text_input(
    "Digite uma categoria ou escreva Todas:",
    value="Todas"
).strip()

if categoria_selecionada not in categorias:
    st.sidebar.warning(
        "Categoria não encontrada. Confira o nome."
    )
    categoria_selecionada = "Todas"

# Aplicar filtro

if categoria_selecionada != "Todas":
    df = df[df["categoria"] == categoria_selecionada]

# ==========================================
# 5. MÉTRICAS DE VENDAS
# ==========================================

# Considerar apenas pedidos concluídos

df_concluidos = df[df["status"] == "concluido"]

# Calcular indicadores

receita = df_concluidos["receita"].sum()

pedidos = df_concluidos["pedido_id"].nunique()

ticket = (
    receita / pedidos
    if pedidos > 0
    else 0
)

clientes = df_concluidos["cliente_id"].nunique()

# Calcular taxa de cancelamento

total_pedidos = df["pedido_id"].nunique()

cancelados = df[
    df["status"] == "cancelado"
]["pedido_id"].nunique()

taxa_cancelamento = (
    cancelados / total_pedidos * 100
    if total_pedidos > 0
    else 0
)

# ==========================================
# 6. EXIBIÇÃO DOS INDICADORES
# ==========================================

col1, col2, col3, col4, col5 = st.columns(5)

col1.write("**Receita Total**")
col1.write(f"R$ {receita:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

col2.write("**Pedidos Concluídos**")
col2.write(pedidos)

col3.write("**Ticket Médio**")
col3.write(f"R$ {ticket:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

col4.write("**Clientes Únicos**")
col4.write(clientes)

col5.write("**Taxa de Cancelamento**")
col5.write(f"{taxa_cancelamento:.2f}%".replace(".", ","))

# ==========================================
# 7. GRÁFICO DE RECEITA MENSAL
# ==========================================

st.subheader("Receita Mensal")

df_concluidos = df_concluidos.copy()

df_concluidos["mes"] = (
    df_concluidos["data"]
    .dt.to_period("M")
    .astype(str)
)

receita_mensal = (
    df_concluidos
    .groupby("mes")["receita"]
    .sum()
    .reset_index()
)

fig = px.line(
    receita_mensal,
    x="mes",
    y="receita",
    markers=True,
    title="Evolução da Receita Mensal"
)

fig.update_layout(
    xaxis_title="Mês",
    yaxis_title="Receita (R$)",
    template="plotly_white"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ==========================================
# 8. ASSISTENTE DE IA
# ==========================================

st.subheader("🤖 Assistente de IA")

pergunta = st.text_input(
    "Faça uma pergunta sobre suas vendas:"
)

if st.button("Consultar IA"):

    if pergunta.strip():

        with st.spinner("Analisando sua pergunta..."):

            resposta = processar_pergunta(
                pergunta,
                df
            )

        st.write("**Resposta da IA:**")
        st.write(resposta)

    else:
        st.warning("Digite uma pergunta antes de consultar.")