
import streamlit as st
from data_loader import load_data 

st.set_page_config(
    layout="wide",
    page_title="Ocorrências Aéreas"
)

df = load_data()

if not df.empty:

    st.title("✈️ Painel de Ocorrências Aéreas")
    st.markdown("Análise interativa de ocorrências aeronáuticas no Brasil.")

    st.sidebar.header("Filtros Interativos")

    classificacao = st.sidebar.multiselect(
        "Selecione a Classificação",
        options=df['ocorrencia_classificacao'].unique(),
        default=df['ocorrencia_classificacao'].unique()
    )

    ufs_disponiveis = sorted(df['ocorrencia_uf'].unique())
    uf_selecionada = st.sidebar.multiselect(
        "Selecione a(s) UF(s)",
        options=ufs_disponiveis,
        default=ufs_disponiveis
    )

    df_filtrado = df[
        (df['ocorrencia_classificacao'].isin(classificacao)) &
        (df['ocorrencia_uf'].isin(uf_selecionada))
    ]

    st.header("Visão Geral")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Ocorrências", df_filtrado.shape[0])
    col2.metric("Total de Acidentes", df_filtrado[df_filtrado['ocorrencia_classificacao'] == 'ACIDENTE'].shape[0])
    col3.metric("Principal Fator", df_filtrado['fator_nome'].value_counts().idxmax())

    st.markdown("---")

    st.header("Análises Visuais")
    
    col_graf1, col_graf2 = st.columns(2)
    
    with col_graf1:
        st.subheader("Ocorrências por Estado (UF)")
        st.bar_chart(df_filtrado['ocorrencia_uf'].value_counts())

    with col_graf2:
        st.subheader("Top 10 Fatores Contribuintes")
        st.bar_chart(df_filtrado['fator_nome'].value_counts().head(10))

    st.header("Dados Detalhados (Filtrados)")
    st.dataframe(df_filtrado.head(100))

else:
    st.error("Não foi possível carregar os dados. Verifique os arquivos CSV na pasta 'data'.")