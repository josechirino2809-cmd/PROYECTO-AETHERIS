import streamlit as st
import numpy as np
import pandas as pd
import time

# Configuración de la página
st.set_page_config(page_title="Proyecto Aetheris - Simulador UAP", layout="wide")

# Estilos CSS
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    h1, h2, h3 { color: #deff9a !important; }
    .stMetric { background-color: #1a1a1a; padding: 15px; border-radius: 10px; border-left: 5px solid #deff9a; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛸 Proyecto Aetheris: Simulador de Ingeniería UAP")
st.subheader("Simulador de Curvatura y Resistencia de Materiales - v1.0")

# --- PARÁMETROS DE LA NAVE ---
st.sidebar.header("⚙️ Configuración de la Nave")
largo = st.sidebar.number_input("Largo (m)", value=17.0)
ancho = st.sidebar.number_input("Ancho (m)", value=10.0)
alto = st.sidebar.number_input("Alto (m)", value=6.0)

st.sidebar.markdown("---")
st.sidebar.header("🔬 Ciencia de Materiales")
material = st.sidebar.selectbox("Composición del Casco", ["Nanotubos de Carbono", "Magnesio-Isótopo 11", "Titanio Grado 5"])

densidades = {"Nanotubos de Carbono": 1600, "Magnesio-Isótopo 11": 1740, "Titanio Grado 5": 4430}

# --- CONTROLES ---
col1, col2 = st.columns([1, 2])
with col1:
    st.header("🎮 Mandos de Vuelo")
    potencia_reactor = st.slider("Potencia del Reactor (Terawatts)", 0, 10000, 500)
    intensidad_warp = st.slider("Factor de Curvatura (Warp)", 0.0, 10.0, 1.0)
    activar_invisibilidad = st.checkbox("Activar Capa de Invisibilidad")

# --- LÓGICA ---
masa_est = (largo * ancho * alto * 0.1) * densidades[material]
energia_requerida = np.exp(intensidad_warp) * 100
integridad = 100 - (intensidad_warp * 8) if intensidad_warp > 5 else 100
if intensidad_warp > 8 and material == "Titanio Grado 5":
    integridad = 0

# --- RESULTADOS ---
with col2:
    st.header("📊 Telemetría")
    m1, m2, m3 = st.columns(3)
    m1.metric("Masa Efectiva", f"{masa_est/1000:.2f} Ton")
    m2.metric("Integridad", f"{integridad:.1f}%")
    m3.metric("Velocidad Est.", f"Mach {intensidad_warp*2.5:.1f}")
    
    st.write("### Balance Energético")
    st.bar_chart(pd.DataFrame({'Sistema': ['Disponible', 'Requerida'], 'TW': [potencia_reactor, energia_requerida]}).set_index('Sistema'))

st.markdown("---")
if potencia_reactor < energia_requerida:
    st.error("⚠️ ENERGÍA INSUFICIENTE")
elif integridad <= 0:
    st.error("💥 COLAPSO ESTRUCTURAL")
else:
    st.success(f"✅ VUELO ESTABLE {'(INVISIBLE)' if activar_invisibilidad else ''}")
