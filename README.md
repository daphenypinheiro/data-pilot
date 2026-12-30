# 📊 Data Pilot — Dashboard Inteligente de Vendas

Dashboard interativo desenvolvido em Python para análise de desempenho comercial, com indicadores de vendas, visualização de dados e integração com inteligência artificial.

## 🖥️ Demonstração

![Dashboard Data Pilot](screenshots/dashboard.png) 

## 🎯 Objetivo do projeto

Transformar dados brutos de vendas em informações úteis para apoiar a tomada de decisões de negócio.

## 📈 Indicadores apresentados

- Receita total
- Pedidos concluídos
- Ticket médio
- Clientes únicos
- Taxa de cancelamento

## ⚙️ Funcionalidades

- Limpeza e preparação de dados com Pandas.
- Padronização dos dados de vendas.
- Cálculo de indicadores de negócio.
- Filtro por categoria.
- Gráfico interativo de receita mensal.
- Integração planejada com IA por meio da API OpenRouter.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter
- Git e GitHub

## 🤖 Inteligência Artificial

O projeto utiliza a proposta de integração com modelos de IA via OpenRouter para interpretar perguntas e acionar ferramentas de análise.

**Princípio do projeto:** Python calcula os indicadores; a IA interpreta os resultados e explica as informações.

## 🚀 Como executar

1. Clone o repositório:

   `git clone https://github.com/daphenypinheiro/data-pilot.git`

2. Entre na pasta:

   `cd data-pilot`

3. Instale as dependências:

   `pip install -r requirements.txt`

4. Configure suas variáveis de ambiente utilizando o arquivo `.env.example` como modelo. Insira sua chave da API OpenRouter no arquivo `.env`.

5. Execute o dashboard:

   `streamlit run app.py`

## 🔐 Segurança

A chave da API deve permanecer no arquivo `.env`, que não deve ser enviado ao GitHub. O arquivo `.env.example` contém apenas um modelo de configuração.

## 👩‍💻 Autoria

Projeto desenvolvido como parte de um portfólio de análise de dados e Python.

**GitHub:** [daphenypinheiro](https://github.com/daphenypinheiro)
