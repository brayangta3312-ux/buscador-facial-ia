from deepface import DeepFace

print("Iniciando búsqueda avanzada en la base de datos...")

foto_a_buscar = "foto1.jpg"
carpeta_bd = "base_de_datos"

try:
    # AQUÍ ESTÁ LA MAGIA: Le decimos que use el modelo "Facenet" que es mucho más inteligente
    resultados = DeepFace.find(
        img_path = foto_a_buscar, 
        db_path = carpeta_bd, 
        model_name = "Facenet", 
        enforce_detection = False
    )
    
    print("\n--- RESULTADOS DE LA BÚSQUEDA ---")
    if len(resultados) > 0 and not resultados[0].empty:
        print("✅ ¡Se encontró a la persona en las siguientes fotos!")
        print(resultados[0])
    else:
        print("❌ No se encontró a esta persona en la base de datos.")

except Exception as e:
    print(f"Ocurrió un error: {e}")