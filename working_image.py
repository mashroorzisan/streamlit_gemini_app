from google import genai
from dotenv import load_dotenv
import os
import streamlit as st
from PIL import Image

images = st.file_uploader(
        'Upload the photos of your note',
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )



load_dotenv()

api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)


if images:
    pil_images =[Image.open(img) for img in images]

    promt = """ Read and summerize the image or imagesin note format at max 100 words,
        Make sure to add necessary markdown and bullet point and number point
        to differentiate different section."""

    restrictions = """Avoid unnecessary words and explanations and greetings and ending greetings.
        such as 'sure let me help you with that'. Be direct and no slangs no abbreviations, no vulgar behaviours"""
        
        
    response = client.models.generate_content(
            model = "gemini-3-flash-preview",
            contents = [pil_images, promt, restrictions]
            )

    st.markdown(response.text)