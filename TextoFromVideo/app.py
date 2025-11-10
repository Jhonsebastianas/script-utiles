# app.py
import streamlit as st
import subprocess
import whisper
import tempfile
import os
from datetime import datetime

st.set_page_config(page_title="Transcriptor de Video 🎬", layout="centered")
st.title("🎬 Transcriptor de Video a Texto (sin límite de tamaño)")
st.write("Ingresa la ruta local de tu video. El sistema extraerá el texto usando Whisper (local).")

# Configuración
WHISPER_MODEL = "small"  # tiny, base, small, medium, large
WHISPER_DEVICE = "cpu"   # usa "cuda" si tienes GPU

# 1️⃣ Ingreso de ruta local
video_path = st.text_input("📁 Ruta completa del archivo de video", 
                           placeholder="/Users/tu_usuario/Videos/mi_video.mov")

if video_path:
    if not os.path.exists(video_path):
        st.error("❌ La ruta especificada no existe. Verifica que el archivo sea accesible.")
        st.stop()

    st.video(video_path)
    st.info("✅ Archivo encontrado. Preparando extracción de audio...")

    # Crear archivo temporal para el audio
    tmp_audio_fd, tmp_audio_path = tempfile.mkstemp(suffix=".wav")
    os.close(tmp_audio_fd)

    # 2️⃣ Extraer audio con ffmpeg
    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        tmp_audio_path
    ]

    try:
        st.info("🎧 Extrayendo audio con ffmpeg...")
        subprocess.run(ffmpeg_cmd, capture_output=True, text=True, check=True)
        st.success("✅ Audio extraído correctamente.")
    except subprocess.CalledProcessError as e:
        st.error("Error al extraer audio con ffmpeg. Asegúrate de tenerlo instalado.")
        st.code(e.stderr)
        os.remove(tmp_audio_path)
        st.stop()

    # 3️⃣ Cargar modelo Whisper
    st.info(f"Cargando modelo Whisper (‘{WHISPER_MODEL}’)...")
    try:
        model = whisper.load_model(WHISPER_MODEL, device=WHISPER_DEVICE)
    except Exception as e:
        st.error("Error al cargar Whisper. Revisa tu instalación de openai-whisper.")
        st.exception(e)
        os.remove(tmp_audio_path)
        st.stop()

    # 4️⃣ Transcribir audio
    st.info("🧠 Transcribiendo el audio... Esto puede tardar unos minutos.")
    try:
        result = model.transcribe(tmp_audio_path, fp16=False)
        text = result.get("text", "")
    except Exception as e:
        st.error("Error durante la transcripción.")
        st.exception(e)
        text = ""

    # 5️⃣ Mostrar transcripción
    st.subheader("📝 Transcripción completa")
    st.text_area("Texto transcrito:", value=text, height=300)

    # 6️⃣ Guardar a archivo
    filename = f"transcripciones/transcripcion_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)

    with open(filename, "rb") as f:
        file_bytes = f.read()

    st.download_button(
        label="📥 Descargar transcripción",
        data=file_bytes,
        file_name=filename,
        mime="text/plain"
    )

    # 7️⃣ Limpieza
    os.remove(tmp_audio_path)
    # puedes eliminar también el .txt si no lo quieres en disco
    # os.remove(filename)
