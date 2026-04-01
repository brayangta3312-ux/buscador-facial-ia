from icrawler.builtin import BingImageCrawler
import os

print("🕷️ Despertando a la araña web...")
print("Buscando y descargando imágenes de internet en piloto automático...\n")

# 1. Le decimos a la araña dónde guardar su botín (tu carpeta actual de fotos)
carpeta_destino = 'base_de_datos'
araña = BingImageCrawler(storage={'root_dir': carpeta_destino})

# 2. LA CACERÍA: Le decimos qué buscar y el límite. 
# Vamos a pedirle 50 fotos de golpe para ir a lo grande.
termino_busqueda = "rostros de personas famosos de frente"
cantidad = 50 

try:
    araña.crawl(keyword=termino_busqueda, max_num=cantidad)
    print(f"\n✅ ¡Cacería terminada! Se guardaron nuevas imágenes en la carpeta '{carpeta_destino}'.")
    
except Exception as e:
    print(f"❌ Ocurrió un error con la conexión: {e}")