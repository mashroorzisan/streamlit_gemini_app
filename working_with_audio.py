import streamlit as st
from gtts import gTTS
import io

#1. text
text = "oi, cunt, you cum swilling butt pirate, listen up! Aw-roi' mate, I fink this is workin' a treat, innit?welcome to this audio buffer where no audio is saved locally instead it creates a buffer in ram"

#2.speech
speech = gTTS(text, lang='en-uk',  slow=False)

#3.save audio speech/ make an audio buffer in ram
# speech.save('welcome.mp3')

audio_buffer = io.BytesIO()
speech.write_to_fp(audio_buffer)

#4.run with streamlit
st.audio(audio_buffer)