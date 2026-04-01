import streamlit as st
import requests
from PIL import Image

st.set_page_config(page_title="Buscador Facial Pro", page_icon="🔍")
st.title("🔍 Mi Buscador de Rostros (Arquitectura Pro)")
st.write("Sube una fotografía. Esta web se conectará a nuestro potente servidor API para buscarla.")

archivo_subido = st.file_uploader("Sube la foto a investigar", type=['jpg', 'jpeg', 'png'])

if archivo_subido is not None:
    # 1. Mostrar la foto
    imagen_usuario = Image.open(archivo_subido)
    st.image(imagen_usuario, caption='Foto a investigar', width=300)
    
    st.info("🌐 Enviando foto al servidor API... por favor espera.")
    
    try:
        # 2. Preparamos el archivo para enviarlo por "internet" a nuestra API
        archivos_para_enviar = {"archivo": (archivo_subido.name, archivo_subido.getvalue(), archivo_subido.type)}
        
        # 3. ¡LA LLAMADA! Le tocamos la puerta al servidor que está en el puerto 8000
        respuesta = requests.post("http://127.0.0.1:8000/buscar_rostro/", files=archivos_para_enviar)
        
        # 4. Leemos el mensaje JSON que nos regresó el servidor
        datos_servidor = respuesta.json()
        
        if respuesta.status_code == 200 and datos_servidor.get("estatus") == "exito":
            st.success("✅ ¡El servidor encontró una coincidencia!")
            
            # Extraemos la información del mensaje
            foto_encontrada = datos_servidor["coincidencia"]
            certeza = datos_servidor["nivel_de_certeza"]
            
            st.write(f"### Mejor resultado (Distancia matemática: {certeza:.2f}):")
            st.image(foto_encontrada, width=300)
        else:
            st.error(f"❌ El servidor respondió: {datos_servidor.get('mensaje', 'No se encontró nada')}")

    except Exception as e:
        st.error("🚨 No se pudo conectar con el servidor. ¿Está encendida la API en la otra terminal?")