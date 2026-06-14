import streamlit as st
import requests
import folium
from streamlit_folium import st_folium
import pandas as pd
from streamlit_autorefresh import st_autorefresh    
import base64

# Configurações do Supabase
SUPABASE_URL = "https://luyxslhdqcwifibiinmp.supabase.co/rest/v1/totem_dados"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imx1eXhzbGhkcWN3aWZpYmlpbm1wIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODEzMzE5NzUsImV4cCI6MjA5NjkwNzk3NX0.-HJOxiinUyiuaKmeLnyVcRFruzbzO9HsepGcvBIl0tc"

headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}"
}

st.set_page_config(page_title="S.O.U - Viçosa", layout="wide")

# Leitura e conversão da imagem para base64
with open("logo_sou.png", "rb") as image_file:
    img_base64 = base64.b64encode(image_file.read()).decode()

# Injeção de CSS e HTML com a imagem processada em base64 e classe do rodapé
st.markdown(f"""
<style>
    .barra-superior {{
        background-color: #0b1f44;
        padding: 25px;
        border-radius: 8px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
    }}
    .barra-superior img {{
        height: 70px;
        position: absolute;
        left: 25px;
    }}
    .barra-superior h1 {{
        color: #ffffff !important;
        margin: 0;
        font-weight: 800;
        font-size: 2.5rem;
    }}
    h2, h3 {{
        color: #00b4d8 !important;
        font-weight: 600;
    }}
    div[data-testid="stDataFrame"] {{
        border: 1px solid #00b4d8;
        border-radius: 6px;
        overflow: hidden;
    }}
    .rodape {{
        background-color: #0b1f44;
        text-align: center;
        padding: 15px;
        border-radius: 8px;
        margin-top: 40px;
        box-shadow: 0px -4px 6px rgba(0, 0, 0, 0.1);
    }}
    .rodape p {{
        color: #ffffff !important;
        margin: 0;
        font-size: 1.1rem;
        font-weight: 500;
    }}
</style>
<div class="barra-superior">
    <img src="data:image/png;base64,{img_base64}" alt="Logo S.O.U">
    <h1>S.O.U - Viçosa, Sistema de Ocorrências Urbanas</h1>
</div>
""", unsafe_allow_html=True)

st_autorefresh(interval=5000, key="atualizacao_totem")

# Requisição GET para obter os dados do banco
response = requests.get(SUPABASE_URL, headers=headers)

if response.status_code == 200:
    dados = response.json()
    
    if dados:
        # Conversão para DataFrame do Pandas e conversão de data
        df = pd.DataFrame(dados)
        if 'created_at' in df.columns:
            df['created_at'] = pd.to_datetime(df['created_at'])
            
        # Tratamento da ausência da coluna caso registros antigos não possuam a variável
        if 'status' not in df.columns:
            df['status'] = 'Em aberto'
        
        # Determina as variáveis espaciais lendo a sessão antes da renderização
        zoom_inicial = 14
        centro_mapa = [df['latitude'].iloc[0], df['longitude'].iloc[0]]
        
        if "tabela_selecao" in st.session_state:
            selecao = st.session_state["tabela_selecao"]["selection"]["rows"]
            if selecao:
                idx = selecao[0]
                centro_mapa = [df['latitude'].iloc[idx], df['longitude'].iloc[idx]]
                zoom_inicial = 18
        
        # Criação do layout redimensionado em duas colunas (Mapa expandido e Tabela)
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.subheader("Visualização Espacial")
            m = folium.Map(location=centro_mapa, zoom_start=zoom_inicial)
            
            # Adiciona marcadores no mapa baseado nos registros do banco
            for _, row in df.iterrows():
                descricao_str = str(row['descricao'])
                status_str = str(row['status'])
                cor_marcador = 'gray'
                
                if 'Tipo: 1' in descricao_str:
                    cor_marcador = 'brown'
                elif 'Tipo: 2' in descricao_str:
                    cor_marcador = 'green'
                elif 'Tipo: 3' in descricao_str:
                    cor_marcador = 'lightgray'
                elif 'Tipo: 4' in descricao_str:
                    cor_marcador = 'blue'
                    
                if status_str == 'Resolvido':
                    cor_marcador = 'black'
                    
                popup_texto = f"ID: {row['id']}<br>Código: {row['descricao']}<br>Status: {status_str}<br>Data: {row['created_at']}"
                
                folium.CircleMarker(
                    location=[row['latitude'], row['longitude']],
                    radius=8,
                    color=cor_marcador,
                    fill=True,
                    fill_color=cor_marcador,
                    fill_opacity=0.9,
                    popup=popup_texto,
                    tooltip=f"Totem Código {row['descricao']}"
                ).add_to(m)
            
            # Renderiza o mapa na interface com altura expandida e largura dinâmica
            st_folium(m, height=700, use_container_width=True, key="mapa_folium")
            
        with col2:
            st.subheader("Registros Cadastrados")
            st.dataframe(
                df[['id', 'descricao', 'status', 'created_at']], 
                use_container_width=True,
                hide_index=True,
                on_select="rerun",
                selection_mode="single-row",
                key="tabela_selecao",
                column_config={
                    "id": st.column_config.NumberColumn("ID", format="%d"),
                    "descricao": st.column_config.TextColumn("Classificação"),
                    "status": st.column_config.TextColumn("Status"),
                    "created_at": st.column_config.DatetimeColumn("Data e Hora", format="DD/MM/YYYY - HH:mm")
                }
            )
            
            # Botão para atualizar a página e buscar novos inputs do hardware
            if st.button("Atualizar Dados"):
                st.rerun()
    else:
        st.info("Nenhum dado registrado no banco de dados até o momento.")
else:
    st.error(f"Falha na comunicação com o Supabase. Status: {response.status_code}")

# Injeção do HTML do rodapé
st.markdown("""
<div class="rodape">
    <p>S.O.U - Viçosa, 2026.<br>Desenvolvido no SmartCamp 2026  </p>
    <p>Contato: <a href="mailto:souvicosa@gmail.com" style="color: #00b4d8; text-decoration: none;">souvicosa@gmail.com</a></p>
</div>
""", unsafe_allow_html=True)