import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import io

st.title("Language Translation Tool")

text = st.text_area("Enter text")

source = st.selectbox("Source Language", ["en", "hi", "te", "ta"])

target = st.selectbox("Target Language", ["te", "en", "hi", "ta"])

if st.button("Translate"):
    translated = GoogleTranslator(source=source, target=target).translate(text)
    st.success(translated)
    tts = gTTS(text=translated, lang=target)
    audio_bytes = io.BytesIO()
    tts.write_to_fp(audio_bytes)

    st.audio(audio_bytes.getvalue(), format="audio/mp3")