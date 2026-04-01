import chromadb
from deepface import DeepFace
import os

print("📦 Inicializando Base de Datos Vectorial (Chroma)...")

# 1. Creamos la base de datos (se guardará en una nueva carpeta en tu proyecto)
cliente_chroma = chromadb.PersistentClient(path="./mi_base_vectorial")

# 2. Creamos una "colección" (es como crear una tabla en Excel llamada 'rostros')
coleccion = cliente_chroma.get_or_create_collection(name="rostros")

carpeta_fotos = "base_de_datos"
archivos = os.listdir(carpeta_fotos)

print(f"Encontradas {len(archivos)} fotos. Comenzando extracción...\n")

for archivo in archivos:
    # Ignorar archivos que no sean imágenes
    if not archivo.lower().endswith(('.png', '.jpg', '.jpeg')):
        continue
        
    ruta_completa = os.path.join(carpeta_fotos, archivo)
    
    try:
        # Extraemos el vector matemático (la huella digital)
        rostro = DeepFace.represent(img_path=ruta_completa, model_name="Facenet", enforce_detection=False)
        vector = rostro[0]["embedding"]
        
        # 3. Guardamos el vector en ChromaDB
        coleccion.add(
            embeddings=[vector],
            metadatas=[{"ruta_foto": ruta_completa}], # ¡Súper importante! Guardamos de dónde viene la foto
            ids=[archivo] # Usamos el nombre del archivo como ID único
        )
        print(f"✅ Huella guardada: {archivo}")
        
    except Exception as e:
        print(f"❌ No se pudo procesar {archivo}. ¿Hay un rostro visible?")

print("\n🚀 ¡Base de datos vectorial construida y lista para buscar!")