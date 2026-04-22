import streamlit as st
import os
import fitz
from PIL import Image

# CONFIGURACIÓN
st.set_page_config(page_title="Buscador PDF", layout="centered")

CARPETA = "fichas_tecnicas"

if not os.path.exists(CARPETA):
    os.makedirs(CARPETA)

# ESTILOS
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-color: #eaf7f0;
}

h1 {
    text-align: center;
    color: #14532d;
}

button {
    background-color: #166534 !important;
    color: white !important;
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

# TÍTULO
st.title("📄 Buscador de Fichas Técnicas")

# SUBIR PDFs
archivos = st.file_uploader("Sube tus PDFs", type="pdf", accept_multiple_files=True)

if archivos:
    for archivo in archivos:
        ruta = os.path.join(CARPETA, archivo.name)
        with open(ruta, "wb") as f:
            f.write(archivo.read())
    st.success("✅ PDFs cargados correctamente")

# BUSCADOR
busqueda = st.text_input("🔎 Buscar palabra dentro del PDF")

# LISTA DE PDFs
archivos_pdf = [f for f in os.listdir(CARPETA) if f.endswith(".pdf")]

if archivos_pdf:
    archivo = st.selectbox("Selecciona un PDF", archivos_pdf)
    ruta = os.path.join(CARPETA, archivo)

    st.subheader(f"📄 {archivo}")

    doc = fitz.open(ruta)

    resultados = []

    for i, pagina in enumerate(doc):
        texto = pagina.get_text()

        if busqueda:
            if texto and busqueda.lower() in texto.lower():
                resultados.append((i, pagina, texto))
        else:
            resultados.append((i, pagina, texto))

    if resultados:
        st.success(f"Se encontraron {len(resultados)} páginas")

        for i, pagina, texto in resultados:
            pix = pagina.get_pixmap(matrix=fitz.Matrix(2,2))
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            # MODO MÓVIL (vertical)
            st.image(img, caption=f"Página {i+1}", use_container_width=True)
            st.text_area(f"Texto página {i+1}", texto, height=200)

            st.markdown("---")
    else:
        st.warning("No se encontraron coincidencias")
else:
    st.info("Sube un PDF para comenzar")