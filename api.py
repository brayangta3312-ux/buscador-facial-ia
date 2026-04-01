from fastapi import FastAPI, UploadFile, File
import chromadb
from deepface import DeepFace
import shutil
import os

# 1. Iniciamos el servidor de la API
app = FastAPI(title="Motor API - Buscador de Rostros", version="1.0")

# 2. Conectamos la base de datos al arrancar
cliente_chroma = chromadb.PersistentClient(path="./mi_base_vectorial")
coleccion = cliente_chroma.get_collection(name="rostros")

# 3. Creamos el "Endpoint" (La puerta de entrada para las fotos)
@app.post("/buscar_rostro/")
async def buscar(archivo: UploadFile = File(...)):
    
    # Guardamos la foto que nos envíe el usuario temporalmente
    ruta_temp = f"temp_{archivo.filename}"
    with open(ruta_temp, "wb") as buffer:
        shutil.copyfileobj(archivo.file, buffer)
        
    try:
        # Extraemos la huella matemática
        rostro = DeepFace.represent(img_path=ruta_temp, model_name="Facenet", enforce_detection=False)
        vector_busqueda = rostro[0]["embedding"]
        
        # Buscamos en ChromaDB
        resultados = coleccion.query(query_embeddings=[vector_busqueda], n_results=1)
        
        foto_encontrada = resultados['metadatas'][0][0]['ruta_foto']
        distancia = resultados['distances'][0][0]
        
        os.remove(ruta_temp) 
        
        # --- LA NUEVA REGLA DE SEGURIDAD (UMBRAL) ---
        umbral_maximo = 85.0 # Si el número es mayor a esto, son personas diferentes
        
        if distancia > umbral_maximo:
            return {
                "estatus": "error", 
                "mensaje": f"No estás en la base de datos. (El rostro más cercano estaba a {distancia:.2f} de distancia, pero no es coincidencia)."
            }
        else:
            return {
                "estatus": "exito", 
                "mensaje": "Rostro encontrado",
                "coincidencia": foto_encontrada, 
                "nivel_de_certeza": distancia
            }
        
    except Exception as e:
        if os.path.exists(ruta_temp):
            os.remove(ruta_temp)
        return {"estatus": "error", "mensaje": "No se detectó un rostro claro."}