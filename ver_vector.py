from deepface import DeepFace

print("Extrayendo la huella digital matemática del rostro...")

# Usaremos tu foto de prueba
foto = "foto1.jpg"

try:
    # La función 'represent' no compara, solo traduce la foto a números
    rostro = DeepFace.represent(img_path=foto, model_name="Facenet", enforce_detection=False)
    
    # El "embedding" es la lista de números que representa el rostro
    vector = rostro[0]["embedding"]
    
    print("\n✅ ¡Huella extraída con éxito!")
    print(f"El modelo Facenet resumió tu rostro en exactamente {len(vector)} números.")
    print("\nAquí están los primeros 5 números que te identifican:")
    print(vector[:5]) # Solo mostramos 5 para no llenar tu pantalla

except Exception as e:
    print(f"Ocurrió un error: {e}")