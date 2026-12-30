# Data Pilot - Dashboard de Vendas

Dashboard interativo para análise de desempenho de vendas, desenvolvido com Python, Pandas, Streamlit e Plotly.

## Funcionalidades

- Limpeza e preparação dos dados com Pandas.
- Cálculo de indicadores de vendas.
- Receita total.
- Pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Filtro por categoria.
- Gráfico de evolução da receita mensal.

## Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter

## Como executar

1. Clone este repositório.
2. Instale as dependências:

   pip install -r requirements.txt

3. Configure as variáveis de ambiente no arquivo `.env`.
4. Execute o dashboard:

   streamlit run app.py

## Segurança

A chave da API deve ficar no arquivo `.env`, que não deve ser enviado ao GitHub.

Utilize o arquivo `.env.example` como modelo de configuração.
