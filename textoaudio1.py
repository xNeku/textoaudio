from gtts import gTTS
import os

# 1. Nombre del archivo de texto que debe estar en la misma carpeta
archivo_texto = "evs.txt" 
nombre_salida = "audio_resultado.mp3"

# 2. Comprobar si el archivo existe
if os.path.exists(archivo_texto):
    with open(archivo_texto, "r", encoding="utf-8") as f:
        contenido = f.read()

    # 3. Crear el audio
    # lang='es' para español
    # slow=True para que hable más lento (quítalo o pon False para velocidad normal)
    tts = gTTS(text=contenido, lang='es', slow=False)

    # 4. Guardar el archivo
    tts.save(nombre_salida)
    print(f"¡Éxito! El audio se ha guardado como: {nombre_salida}")
else:
    print(f"Error: No encontré el archivo '{archivo_texto}' en esta carpeta.")