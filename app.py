import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Top Song Predictor & Player", page_icon="🎵", layout="centered")

# 1. Cargar el modelo guardado
@st.cache_resource
def cargar_modelo():
    return joblib.load('modelo_random_forest.joblib')

modelo = cargar_modelo()

st.title("🎵 Detector de Éxitos & Reproductor Musical")
st.write("¡Ingresa los detalles de tu canción favorita, conoce más sobre ella, escucha una muestra y predice si será un **Top 1**!")

# 2. Base de datos simulada de canciones para demostración interactiva
canciones_demo = {
    "Timber - Pitbull ft. Ke$ha": {
        "genre": "Urban",
        "mood": "Excited",
        "tempo": "Medium Tempo",
        "durationSeg": 223.0,
        "anioNacimiento": 1993.0,
        "artist_type": "Mixed",
        "audio_url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
        "img_url": "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?w=500&auto=format&fit=crop&q=60"
    },
    "Blank Space - Taylor Swift": {
        "genre": "Pop",
        "mood": "Energizing",
        "tempo": "Medium Tempo",
        "durationSeg": 231.0,
        "anioNacimiento": 1989.0,
        "artist_type": "Female",
        "audio_url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
        "img_url": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=500&auto=format&fit=crop&q=60"
    },
    "Believer - Imagine Dragons": {
        "genre": "Rock",
        "mood": "Empowering",
        "tempo": "Medium Tempo",
        "durationSeg": 204.0,
        "anioNacimiento": 1987.0,
        "artist_type": "Mixed",
        "audio_url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3",
        "img_url": "https://images.unsplash.com/photo-1498038432885-c6f3f1b912ee?w=500&auto=format&fit=crop&q=60"
    }
}

# 3. Interfaz de usuario
st.header("🔍 Buscar o Introducir Canción")
opcion_cancion = st.selectbox("Selecciona una canción de ejemplo rápida o elige 'Personalizar'", ["Personalizar"] + list(canciones_demo.keys()))

# Variables por defecto
def_title = ""
def_artist = ""
def_genre = "Pop"
def_mood = "Energizing"
def_tempo = "Medium Tempo"
def_duration = 210
def_birth = 1990
def_artist_type = "Female"
def_audio = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3"
def_img = "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=500&auto=format&fit=crop&q=60"

is_custom = opcion_cancion == "Personalizar"

if not is_custom:
    datos_demo = canciones_demo[opcion_cancion]
    partes = opcion_cancion.split(" - ")
    def_title = partes[0]
    def_artist = partes[1]
    def_genre = datos_demo["genre"]
    def_mood = datos_demo["mood"]
    def_tempo = datos_demo["tempo"]
    def_duration = int(datos_demo["durationSeg"])
    def_birth = int(datos_demo["anioNacimiento"])
    def_artist_type = datos_demo["artist_type"]
    def_audio = datos_demo["audio_url"]
    def_img = datos_demo["img_url"]

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Información General")
    titulo = st.text_input("Título de la Canción", value=def_title if def_title else "Mi Canción Favorita")
    artista = st.text_input("Nombre del Artista", value=def_artist if def_artist else "Artista Estrella")
    genero = st.selectbox("Género Musical", ['Traditional', 'Pop', 'Urban', 'Alternative & Punk', 'Rock', 'Electronica', 'Jazz', 'Country', 'Other'], index=['Traditional', 'Pop', 'Urban', 'Alternative & Punk', 'Rock', 'Electronica', 'Jazz', 'Country', 'Other'].index(def_genre))
    mood = st.selectbox("Estado de ánimo (Mood)", ['Empowering', 'Cool', 'Energizing', 'Yearning', 'Defiant', 'Excited', 'Sensual', 'Urgent', 'Sophisticated', 'Rowdy', 'Brooding', 'Upbeat', 'Aggressive', 'Melancholy', 'Gritty', 'Romantic', 'Sentimental', 'Fiery', 'Easygoing', 'Peaceful', 'Stirring', 'Lively', 'Other'], index=['Empowering', 'Cool', 'Energizing', 'Yearning', 'Defiant', 'Excited', 'Sensual', 'Urgent', 'Sophisticated', 'Rowdy', 'Brooding', 'Upbeat', 'Aggressive', 'Melancholy', 'Gritty', 'Romantic', 'Sentimental', 'Fiery', 'Easygoing', 'Peaceful', 'Stirring', 'Lively', 'Other'].index(def_mood))

with col2:
    st.subheader("Atributos Técnicos")
    tempo = st.selectbox("Ritmo / Tempo", ['Slow Tempo', 'Medium Tempo', 'Fast Tempo'], index=['Slow Tempo', 'Medium Tempo', 'Fast Tempo'].index(def_tempo))
    duracion = st.slider("Duración (Segundos)", min_value=10, max_value=600, value=def_duration)
    anio_nacimiento = st.number_input("Año de Nacimiento del Artista", min_value=1930, max_value=2026, value=def_birth)
    tipo_artista = st.selectbox("Tipo de Artista", ['Male', 'Female', 'Mixed'], index=['Male', 'Female', 'Mixed'].index(def_artist_type))

# Campos adicionales opcionales para personalización de multimedia
if is_custom:
    with st.expander("🖥️ Estética de la Ficha (Opcional)"):
        def_img = st.text_input("URL de la Imagen de Portada (Debe ser un link directo .jpg / .png)", value=def_img)
        def_audio = st.text_input("URL de un archivo de Audio (Debe ser un link directo .mp3)", value="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3")

# 4. Mostrar panel de la canción con reproducción multimedia e imagen
st.write("---")
st.subheader("🔊 Ficha de la Canción")

c_img, c_audio = st.columns([1, 2])
with c_img:
    try:
        st.image(def_img, caption=f"{titulo} - {artista}", use_container_width=True)
    except Exception:
        # Si la imagen falla (ej. link de youtube o caída de url), muestra un placeholder estético por defecto
        st.image("https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=500&auto=format&fit=crop&q=60", caption=f"{titulo} - {artista} (Carátula no disponible)", use_container_width=True)
with c_audio:
    st.write(f"**Canción:** {titulo}")
    st.write(f"**Artista:** {artista}")
    st.write(f"**Género:** {genero} | **Ánimo:** {mood}")
    if def_audio:
        try:
            st.audio(def_audio, format="audio/mp3")
        except Exception:
            st.warning("⚠️ No se pudo reproducir la muestra. Asegúrate de colocar un enlace de audio directo .mp3 válido (Los enlaces de YouTube no son válidos aquí).")
    else:
        st.info("ℹ️ No se ha proporcionado un archivo de audio para reproducción.")

# 5. Botón y lógica de Predicción
st.write("---")
if st.button("🔮 Analizar Posibilidades de Éxito"):
    # Crear un registro con las columnas base originales
    registro = pd.DataFrame([{
        'chart_date': 20141026,
        'durationSeg': float(duracion),
        'anioNacimiento': float(anio_nacimiento),
        'mood': mood,
        'tempo': tempo,
        'genre': genero,
        'artist_type': tipo_artista
    }])

    # Aplicar One-Hot Encoding al registro del usuario
    registro_encoded = pd.get_dummies(registro, columns=['mood', 'tempo', 'genre', 'artist_type'])

    # Recuperar las columnas EXACTAS con las que se entrenó el Random Forest
    columnas_entrenamiento = list(modelo.feature_names_in_)

    # Asegurar que todas las columnas que el modelo espera estén presentes en el registro
    for col in columnas_entrenamiento:
        if col not in registro_encoded.columns:
            registro_encoded[col] = 0

    # Reordenar y filtrar las columnas para que coincidan idénticamente al set de entrenamiento
    registro_encoded = registro_encoded[columnas_entrenamiento]

    # Convertir a valores enteros/numéricos válidos para evitar problemas con booleanos
    registro_encoded = registro_encoded.astype(float)

    # Realizar predicción
    prediccion = modelo.predict(registro_encoded)[0]
    probabilidades = modelo.predict_proba(registro_encoded)[0]

    st.subheader("📈 Predicción del Algoritmo")
    if prediccion == 1:
        st.success(f"🎉 ¡Felicidades! El modelo predice que **'{titulo}'** será un **TOP HIT** con una probabilidad del {probabilidades[1]*100:.2f}%")
    else:
        st.warning(f"📉 El modelo predice que es probable que la canción no alcance el Top 1 (Probabilidad de no ser éxito: {probabilidades[0]*100:.2f}%) ")
