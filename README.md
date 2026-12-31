# 📊 Data Pilot — Dashboard Inteligente de Vendas

O **Data Pilot** é um dashboard interativo de análise de vendas desenvolvido em Python, com integração de Inteligência Artificial para responder perguntas sobre os dados e explicar indicadores de desempenho.

## 🎯 Objetivo

Transformar dados de vendas em informações úteis para apoiar a análise e a tomada de decisões.

## 🚀 Funcionalidades

- Limpeza e preparação de dados com Pandas.
- Conversão e padronização de datas e status.
- Remoção de duplicatas.
- Cálculo automático da receita.
- Dashboard interativo com Streamlit.
- Indicadores de desempenho:
  - Receita total.
  - Pedidos concluídos.
  - Ticket médio.
  - Clientes únicos.
  - Taxa de cancelamento.
- Filtro por categoria.
- Gráfico de evolução mensal da receita com Plotly.
- Assistente de IA integrado ao OpenRouter.
- Uso de ferramentas Python para calcular indicadores e responder perguntas em linguagem natural.

## 🤖 Inteligência Artificial

O Data Pilot possui um assistente de IA que interpreta perguntas dos usuários, identifica a ferramenta Python adequada, executa o cálculo e apresenta uma explicação simples dos resultados.

**Exemplo de pergunta:**

"Qual foi a receita total das vendas concluídas?"

**Resultado validado:**

R$ 653.416,96.

A regra central do projeto é: **Python calcula, IA explica.**

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter API
- Git e GitHub

## 🔐 Segurança

A chave da API é armazenada em variáveis de ambiente ou nos Secrets do Streamlit Cloud.

O arquivo `.env` não deve ser publicado no GitHub. Utilize o `.env.example` como modelo de configuração.

## ▶️ Como executar localmente

1. Clone o repositório:

   `git clone https://github.com/daphenypinheiro/data-pilot.git`

2. Instale as dependências:

   `pip install -r requirements.txt`

3. Configure as variáveis no arquivo `.env`.

4. Execute o dashboard:

   `streamlit run app.py`

![Dashboard Data Pilot](https://raw.githubusercontent.com/daphenypinheiro/data-pilot/main/screenshots/dashboard.png)

## 👩‍💻 Autoria

Projeto desenvolvido por **Dapheny Pinheiro**.
