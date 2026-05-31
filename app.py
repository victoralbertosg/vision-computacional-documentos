import streamlit as st
import cv2
import numpy as np
import os
from clasificador import DocumentClassifier
from generar_datos import generar_dataset
import tempfile
from PIL import Image

# Configuración de página
st.set_page_config(page_title="IA Vision - Mesa de Partes", layout="wide")

st.title("🏛️ Sistema de Clasificación de Documentos Académicos")
st.markdown("""
Esta interfaz permite probar el motor de visión computacional para la validación automática de trámites.
El sistema detecta el **tipo de documento**, la presencia de **sellos institucionales** (azules) y **firmas**.
""")

# Lado izquierdo: Configuración y carga
with st.sidebar:
    st.header("Control de Datos")
    if st.button("Generar Nuevos Datos de Prueba"):
        generar_dataset(5, "dataset")
        st.success("¡5 documentos generados en folder 'dataset'!")
    
    st.divider()
    st.header("Cargar Documento")
    uploaded_file = st.file_uploader("Subir imagen de documento (JPG/PNG)", type=['jpg', 'png', 'jpeg'])

# Inicializar clasificador
classifier = DocumentClassifier()

# Lógica principal
if uploaded_file is not None:
    # Guardar temporalmente para procesar
    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(uploaded_file.read())
    img_path = tfile.name
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Documento Original")
        st.image(uploaded_file, use_container_width=True)
    
    with col2:
        st.subheader("Resultado del Análisis")
        with st.spinner("Analizando con pipeline de visión..."):
            result = classifier.classify(img_path)
            processed_img = classifier.visualize_result(result)
            
            # Convertir BGR a RGB para Streamlit
            processed_img_rgb = cv2.cvtColor(processed_img, cv2.COLOR_BGR2RGB)
            st.image(processed_img_rgb, use_container_width=True)
            
            # Mostrar métricas
            m1, m2, m3 = st.columns(3)
            m1.metric("Tipo", result["tipo_predicho"])
            m2.metric("Sello", "✅" if result["tiene_sello"] else "❌")
            m3.metric("Firma", "✅" if result["tiene_firma"] else "❌")
            
            if result["valido"]:
                st.success("✅ DOCUMENTO VALIDADO: Cumple con todos los requisitos estructurales.")
            else:
                st.error("⚠️ DOCUMENTO RECHAZADO: Faltan elementos obligatorios.")

else:
    # Galería de ejemplos
    st.info("👈 Cargue un documento o genere datos de prueba para comenzar.")
    if os.path.exists("dataset"):
        st.subheader("Galería de Ejemplos en Carpeta 'dataset'")
        files = [f for f in os.listdir("dataset") if f.endswith(".jpg")]
        if files:
            selected_file = st.selectbox("Seleccione un archivo de ejemplo", files)
            if selected_file:
                path = os.path.join("dataset", selected_file)
                st.image(path, caption=selected_file, width=400)
                if st.button("Analizar Ejemplo Seleccionado"):
                    # Simular carga
                    result = classifier.classify(path)
                    processed_img = classifier.visualize_result(result)
                    st.image(cv2.cvtColor(processed_img, cv2.COLOR_BGR2RGB), use_container_width=True)
                    if result["valido"]: st.success("Documento OK") 
                    else: st.error("Faltan elementos")
