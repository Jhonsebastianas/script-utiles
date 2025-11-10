# 🎬 Transcriptor de Video a Texto con Whisper + Streamlit

Esta aplicación permite **extraer el texto hablado de un video** (en formato `.mp4`, `.mov`, `.avi`, `.mkv`, `.webm`, etc.) utilizando el modelo **OpenAI Whisper**.  
Funciona completamente **en local** — sin enviar tus archivos a ningún servidor externo.

---

## 🚀 Características

✅ Interfaz web simple con **Streamlit**  
✅ Soporta múltiples formatos de video  
✅ Usa **FFmpeg** para extraer el audio  
✅ Transcripción con **Whisper** (modelos: `tiny`, `base`, `small`, `medium`, `large`)  
✅ Genera archivo `.txt` descargable con el texto completo

---

## 📦 Requisitos

- Python **3.9 o superior**
- [FFmpeg](https://ffmpeg.org/download.html) instalado y accesible en tu PATH
- Librerías listadas en `requirements.txt`

Para verificar que `ffmpeg` está instalado correctamente:

```bash
ffmpeg -version
```

## ⚙️ Instalación

### 1. Clonar el repositorio:

```bash
git clone https://github.com/tuusuario/transcriptor-video-texto.git
cd transcriptor-video-texto
```

### 2. Crear entorno virtual (opcional pero recomendado):

```bash
python -m venv venv

# En macOS/Linux
source venv/bin/activate

# En Windows
venv\Scripts\activate
```

### 3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## 🧠 Uso

### 1. Ejecuta la aplicación:

```bash
streamlit run app.py
```

### 2. Sube un video (formato `.mp4`, `.mov`, `.avi`, `.mkv`, `.webm`, etc.)

### 3. Espera a que el sistema:

- Extraiga el audio
- Transcriba el texto con Whisper
- Genere el archivo `.txt` descargable

### 4. Descarga la transcripción 📥

## ⚡ Modelos disponibles

Puedes cambiar el modelo Whisper que se usa modificando esta línea en `app.py`:

```bash
WHISPER_MODEL = "small" # tiny, base, small, medium, large
```

💡 Modelos más grandes son más precisos, pero también más lentos y consumen más RAM.

## 🧰 Solución de problemas

### ❌ Error: `ModuleNotFoundError: No module named 'whisper'`

Instala Whisper con:

```bash
pip install openai-whisper
```

## ❌ Error: ffmpeg not found

Instala FFmpeg:

- macOS: brew install ffmpeg
- Ubuntu/Debian: sudo apt install ffmpeg
- Windows: Descargar binarios y añadir a tu PATH.

## 🧑‍💻 Tecnologías utilizadas

- Python
- Streamlit
- OpenAI Whisper
- FFmpeg

## 📄 Licencia

Este proyecto se distribuye bajo la licencia **MIT**.  
¡Úsalo, modifícalo y mejora lo que quieras!

Desarrollado por: @jhonsebastianas 🚀
