import chromadb
from deepface import DeepFace

print("⚡ Iniciando búsqueda ultrarrápida en la base vectorial...")

# 1. Nos conectamos a la base de datos que acabas de crear
cliente_chroma = chromadb.PersistentClient(path="./mi_base_vectorial")
coleccion = cliente_chroma.get_collection(name="rostros")

# 2. Definimos la foto que queremos investigar
foto_a_buscar = "foto1.jpg" # Asegúrate de que esta foto muestre a la persona que quieres buscar

try:
    # 3. Extraemos la huella de la foto a buscar
    rostro = DeepFace.represent(img_path=foto_a_buscar, model_name="Facenet", enforce_detection=False)
    vector_busqueda = rostro[0]["embedding"]
    
    # 4. LA MAGIA: Le pedimos a ChromaDB que traiga el resultado más parecido
    resultados = coleccion.query(
        query_embeddings=[vector_busqueda],
        n_results=1 # Queremos que nos traiga el Top 1 de coincidencias
    )
    
    # 5. Extraemos y mostramos la información
    ruta_encontrada = resultados['metadatas'][0][0]['ruta_foto']
    distancia = resultados['distances'][0][0] # Qué tan cerca están los vectores (menor es mejor)
    
    print("\n--- RESULTADO DE LA BÚSQUEDA ---")
    print(f"✅ ¡Match encontrado! La persona aparece en la foto: {ruta_encontrada}")
    
    # Explicación de la coincidencia
    if distancia < 150: # Este número puede variar según el modelo, Facenet suele estar por debajo de 100-150 para la misma persona
        print(f"🎯 Coincidencia MUY ALTA (Distancia matemática: {distancia:.2f})")
    else:
        print(f"⚠️ Coincidencia dudosa (Distancia matemática: {distancia:.2f})")

except Exception as e:
    print(f"❌ Ocurrió un error: {e}")