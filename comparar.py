from deepface import DeepFace

print("Iniciando el motor de IA... (puede tardar un momento la primera vez)")

# Reemplaza foto1.jpg y foto2.jpg si tus imágenes tienen otro nombre o formato (.png)
imagen_1 = "foto1.jpg"
imagen_2 = "foto2.jpg"

try:
    # Le decimos a la IA que compare las dos fotos
    resultado = DeepFace.verify(img1_path = imagen_1, img2_path = imagen_2)
    
    # Extraemos la respuesta final
    if resultado["verified"]:
        print("✅ ¡Éxito! La IA confirma que es la MISMA persona.")
    else:
        print("❌ La IA indica que son personas DIFERENTES.")
        
except Exception as e:
    print(f"Hubo un error al procesar las imágenes: {e}")