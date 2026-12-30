
import streamlit as st
import pandas as pd
import plotly.express as px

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
