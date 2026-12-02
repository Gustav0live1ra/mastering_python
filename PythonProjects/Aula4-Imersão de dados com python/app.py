import pandas as pd
import streamlit as st
import plotly.express as px

# ---- configuração da pagina ----
# Define o titulo da pagina, o icone e o layout para ocupar a largura inteira
st.set_page_config(
    page_title="Dashboard de salários na aréa de dados",
    page_icon="📈",
    layout="wide",
)

# --- carregamento de dados ---
df = pd.read_csv('https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv')
# -- barra lateral(filtros) --
st.sidebar.header("🔍Filtros")

#limpar os 'nan'(que não informaram o ano) em work_year
df_limpo = df.dropna()

# -- filtro de ano 
anos_disponiveis = sorted(df_limpo['work_year'].unique())
anos_selecionados = st.sidebar.multiselect("Ano", anos_disponiveis, default=anos_disponiveis)

# -- filtro de senioridade
senioridades_disponiveis = sorted(df['experience_level'].unique())
senioridades_selecionadas = st.sidebar.multiselect("Senioridade", senioridades_disponiveis, default=senioridades_disponiveis)

# -- tipo de contrato
contratos_disponiveis = sorted(df['employment_type'].unique())
contratos_selecionados= st.sidebar.multiselect("Tipo de Contrato", contratos_disponiveis, default=contratos_disponiveis)

# -- tamanho da empresa
tamanhos_disponiveis = sorted(df['company_size'].unique())
tamanhos_selecionados = st.sidebar.multiselect("Tamanho da Empresa", tamanhos_disponiveis, default=tamanhos_disponiveis)


# -- filtragem do DataFrame -- 
# O dataframe principal é filtrado com base nas seleções feitas na barra lateral
df_filtrado = df[
    (df['work_year'].isin(anos_selecionados)) &
    (df['experience_level'].isin(senioridades_selecionadas)) &
    (df['employment_type'].isin(contratos_selecionados)) &
    (df['company_size'].isin(tamanhos_selecionados))
]

#_conteúdo principal
st.title("🎲Dashboard de análise de salários na área de Dados")
st.markdown("Explore os dados salariais na área de dados nos últimos anos. Utilize os filtros à esqueda para refinar sua análise.")


#_métricas principais(KPIs)
st.subheader("Métricas Gerais (salário anual em USD)")

if not df_filtrado.empty:
    salario_medio = df_filtrado['salary_in_usd'].mean()
    salario_maximo = df_filtrado['salary_in_usd'].max()
    total_registros = df_filtrado.shape[0]
    cargo_mais_comum = df_filtrado['job_title'].mode()[0]
else:
    salario_medio, salario_maximo, total_registros, cargo_mais_comum = 0,0,0, ""

col1,col2,col3,col4 = st.columns(4)
col1.metric("Salário médio", f"${salario_medio:,.0f}")
col2.metric('Salário máximo', f"${salario_maximo:,.0f}")
col3.metric('Total de registros', f'{total_registros:,}')
col4.metric("Cargo mais comum", f'{cargo_mais_comum}')

st.markdown('-----')

#_análises visuais com plotly(gráficos)
st.subheader('Gráficos')

col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    if not df_filtrado.empty:
        top_cargos = df_filtrado.groupby('job_title')['salary_in_usd'].mean().nlargest(10).sort_values(ascending=True).reset_index()
        grafico_cargos = px.bar(
            top_cargos,
            x='salary_in_usd',
            y='job_title',
            orientation='h',
            title='Top 10 cargos por salário médio',
            labels={'salary_in_usd': 'Média salárial anual(USD)', 'job_title' : ''}
        )
        grafico_cargos.update_layout(title_x=0.1, yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(grafico_cargos, use_container_width=True)
    else:
        st.warning('Nenhum dado para exibir no gráfico de cargos.')

with col_graf2:
    if not df_filtrado.empty:
        grafico_hist = px.histogram(
            df_filtrado,
            x='salary_in_usd',
            nbins=30,
            title='Distribuição de salários anuais',
            labels={'salary_in_usd' : 'faixa salarial(USD)', 'count' : ''}
        )
        grafico_hist.update_layout(title_x=0.1)
        st.plotly_chart(grafico_hist, use_container_width=True)
    else:
        st.warning('nenhum dado para exibir no gráfico de distribuição')

col_graf3, col_graf4 = st.columns(2)

df_filtrado['remote_ratio'] = df_filtrado['remote_ratio'].replace({
    0 : 'Presencial',
    50 : 'Híbrido',
    100 : 'Remoto'})

with col_graf3:
    if not df_filtrado.empty:
        remoto_contagem = df_filtrado['remote_ratio'].value_counts().reset_index()
        remoto_contagem.columns = ['tipo de trabalho', 'quantidade']
        grafico_remoto = px.pie(
            remoto_contagem,
            names='tipo de trabalho',
            values='quantidade',
            title='Proporção dos tipos de trabalho',
            hole=0.5
        )
        grafico_remoto.update_traces(textinfo='percent + label')
        grafico_remoto.update_layout(title_x=0.1)
        st.plotly_chart(grafico_remoto, use_container_width=True)
    else:
        st.warning('nenhum dado para exibir no gráfico dos tipos de trabalho')
    
with col_graf4:
    if not df_filtrado.empty:    
        df_data_scientist = df_limpo[df_limpo['job_title'] == 'Data Scientist'].copy()
        salarios_paises_ds = df_data_scientist.groupby('employee_residence')['salary_in_usd'].mean().reset_index()
        graf = px.choropleth(
            salarios_paises_ds,
            locations='employee_residence',
            color='salary_in_usd',
            color_continuous_scale='Viridis',
            title='Salário médio anual para Cientistas de Dados por País do Empregado (Top 10)',
            labels={'salary_in_usd' : 'Salário médio', 'employee_residence' : 'País'}
)
        graf.update_layout(title_x=0.1)
        st.plotly_chart(graf, use_container_width=True)
    else:
        st.warning('nenhum dado para exibir no gráfico de países')

#tabela de dados detalhados

st.subheader('dados detalhados')
st.dataframe(df_filtrado)