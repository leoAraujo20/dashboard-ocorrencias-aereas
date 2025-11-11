# src/aerodash/data_loader.py

import pandas as pd
import streamlit as st

DATA_PATH = "data/"

@st.cache_data
def load_data():
    """
    Carrega, limpa e junta os dados das ocorrências, tipos e fatores.
    """
    try:
        
        df_ocorrencia = pd.read_csv(
            DATA_PATH + "ocorrencia.csv", 
            delimiter=";", 
            encoding='latin-1' 
        )
        
        df_tipo = pd.read_csv(
            DATA_PATH + "ocorrencia_tipo.csv", 
            delimiter=";", 
            encoding='latin-1'
        )
        
        df_fator = pd.read_csv(
            DATA_PATH + "fator_contribuinte.csv", 
            delimiter=";", 
            encoding='latin-1'
        )

        df_ocorrencia['ocorrencia_dia'] = pd.to_datetime(
            df_ocorrencia['ocorrencia_dia'], format='%d/%m/%Y', errors='coerce'
        )
        df_ocorrencia.dropna(subset=['ocorrencia_dia'], inplace=True)

        df_merge = pd.merge(
            df_ocorrencia,
            df_tipo,
            on="codigo_ocorrencia1",
            how="left"
        )
        df_final = pd.merge(
            df_merge,
            df_fator,
            on="codigo_ocorrencia3",
            how="left"
        )
        
        return df_final

    except FileNotFoundError:
        st.error(f"Erro: Arquivo de dados não encontrado. Verifique a pasta '{DATA_PATH}'.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Erro ao carregar os dados: {e}")
        return pd.DataFrame()