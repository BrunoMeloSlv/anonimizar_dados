import streamlit as st
import pandas as pd
import hashlib
import random
import string
import io

def anonimizar_hash(df, columns, method='sha256'):
    for col in columns:
        df[col] = df[col].astype(str).apply(
            lambda x: hashlib.new(method, x.encode()).hexdigest()
        )
    return df

def anonimizar_mascara(df, columns, visible=3):
    for col in columns:
        df[col] = df[col].astype(str).apply(
            lambda x: x[:visible]+"*"*(len(x)-visible)
        )
    return df

def anonimizar_random(df, columns):
    for col in columns:
         df[col] = df[col].apply(
             lambda _: ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
         )
    return df

def anonimizar_dataset(df, config):
    if config['hash']:
        df = anonimizar_hash(df, config['hash'])
    if config['mask']:
        df = anonimizar_mascara(df, config['mask'])
    if config['random']:
        df = anonimizar_random(df, config['random'])
    return df

# anonimizar

st.title("🔐 Anonimizador Automático de Planilhas")
st.markdown("Upload uma planilha, escolha as colunas e o tipo de anonimização.")

uploaded_file = st.file_uploader("Envie seu arquivo CSV ou Excel", type=["csv", "xlsx"])

if uploaded_file:

    # Lê o arquivo
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("📄 Visualização dos Dados")
    st.dataframe(df.head())

    cols = list(df.columns)

    st.subheader("⚙ Configuração da Anonimização")

    col_hash = st.multiselect("Colunas para HASH (SHA256)", cols)
    col_mask = st.multiselect("Colunas para MÁSCARA (ex: 123****)", cols)
    col_rand = st.multiselect("Colunas para RANDOMIZAÇÃO", cols)

    config = {
        "hash": col_hash,
        "mask": col_mask,
        "random": col_rand
    }

    if st.button("🚀 Anonimizar Dados"):

        df_anon = anonimizar_dataset(df.copy(), config)

        st.success("Arquivo anonimizado com sucesso!")

        st.subheader("📄 Pré-visualização dos dados anonimizados")
        st.dataframe(df_anon.head())

        # Criar buffer para download
        towrite = io.BytesIO()
        df_anon.to_excel(towrite, index=False, engine='openpyxl')
        towrite.seek(0)

        st.download_button(
            label="⬇ Baixar planilha anonimizada",
            data=towrite,
            file_name="dados_anonimizados.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
