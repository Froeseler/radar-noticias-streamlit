import streamlit as st
import requests
import os
import time


st.set_page_config(page_title="Radar de Notícias", page_icon="📰")

st.title("📰 Radar de Notícias")
st.write("Digite um tema para buscar as últimas notícias.")

API_KEY = st.secrets["NEWS_API_KEY"]

if "contador" not in st.session_state:
    st.session_state.contador = 0


LIMITE_REQUISICOES = 3

if not API_KEY:
    st.error("❌ API Key não encotrada. Configure NEWS_API_KEY")
    st.stop()

tema =st.text_input("Digite um tema (ex: tecnologia, games saúde):")

if st.button("Buscar Notícias"):
    if not tema:
        st.warning("Digite um tema antes de buscar.")
        st.stop()
    
    st.session_state.contador += 1

    if st.session_state.contador > LIMITE_REQUISICOES:
        contador_placeholder = st.empty()
        for i in range(10,0,-1):

            contador_placeholder.warning(f" Rate limit atingido! Aguarde {i} segundos...")
            time.sleep(1)
        
        contador_placeholder.success("Você já pode realizar uma nova busca")
        st.session_state.contador = 1

    url = "https://newsapi.org/v2/everything"

    params = {
        "q":tema,
        "language": "pt",
        "pageSize": 5,
        "apiKey":   API_KEY
    }


    with st.spinner("🔎 Buscando notícias..."):
        response = requests.get(url, params=params)


    if response.status_code == 200:
        dados = response.json()
        artigos = dados.get("articles", [])

        if not artigos:
            st.info("🔎 Nenhuma notícia encontrada.")

        else:
            st.subheader(f"🗞️ Notícas sobre '{tema}'")
            for i, noticia in enumerate(artigos, start =1):
                with st.container():
                    st.markdown(f"### {i}. {noticia['title']}")
                    st.write(f"**Fonte:** {noticia['source']['name']}")
                    if noticia.get("url"):
                        st.markdown(f"Leia mais({noticia['url']})")
                    st.divider()
    
    elif response.status_code == 401:
        st.error("🔐 Erro 401 — API Key inválida")

    elif response.status_code == 429:
        st.error("🚦 Erro 429 — Muitas requisições. Aguarde.")
    
    else:
        st.error(f"❌ Erro inesperado: {response.status_code}")