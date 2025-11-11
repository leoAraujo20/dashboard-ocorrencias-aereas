import streamlit as st
from data_loader import load_data

st.set_page_config(layout="wide", page_title="Ocorrências Aéreas")

df = load_data().drop_duplicates(subset=['codigo_ocorrencia'])

if not df.empty:
    st.title("✈️ Painel de Ocorrências Aéreas")
    st.markdown("Análise interativa de ocorrências aeronáuticas no Brasil.")

    st.sidebar.header("Filtros Interativos")

    classification = st.sidebar.multiselect(
        "Selecione a Classificação",
        options=df["ocorrencia_classificacao"].unique(),
        default=df["ocorrencia_classificacao"].unique(),
    )

    available_states = sorted(df["ocorrencia_uf"].unique())
    selected_state = st.sidebar.multiselect(
        "Selecione a(s) UF(s)", options=available_states, default=available_states
    )

    df_filtered = df[
        (df["ocorrencia_classificacao"].isin(classification))
        & (df["ocorrencia_uf"].isin(selected_state))
    ]

    st.header("Visão Geral")
    col1, col2 = st.columns(2)
    col1.metric("Total de Ocorrências", df_filtered.shape[0])
    col2.metric(
        "Total de Acidentes",
        df_filtered[df_filtered["ocorrencia_classificacao"] == "ACIDENTE"].shape[0],
    )
    col3, col4 = st.columns(2)
    col3.metric("Principal Fator", df_filtered["fator_nome"].value_counts().idxmax())

    year_counts = df_filtered['ocorrencia_dia'].dt.year.value_counts()
    most_common_year = year_counts.idxmax()
    year_count = year_counts.max()          
    col4.metric(
        "Ano com mais ocorrências",
        f"{most_common_year} ({year_count} ocorrências)",
    )

    st.markdown("---")

    st.header("Análises Visuais")

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.subheader("Ocorrências por Estado (UF)")
        st.bar_chart(df_filtered["ocorrencia_uf"].value_counts())

    with col_chart2:
        st.subheader("Top 10 Fatores Contribuintes")
        st.bar_chart(df_filtered["fator_nome"].value_counts().head(10))
    st.header("Dados Detalhados (Filtrados)")
    st.dataframe(df_filtered.head(100))

else:
    st.error(
        "Não foi possível carregar os dados. Verifique os arquivos CSV na pasta 'data'."
    )
