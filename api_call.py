from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io


load_dotenv()

api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

#note generator
def note_generator(images):
    promt = """ Read and summerize the image or imagesin note format at max 100 words,
    Make sure to add necessary markdown and bullet point and number point
    to differentiate different section."""

    restrictions = """Avoid unnecessary words and explanations and greetings and ending greetings.
    such as 'sure let me help you with that'. Be direct and no slangs no abbreviations, no vulgar behaviours"""
    
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, promt, restrictions]
    )
    return response.text

#audio generator
def audio_transcription(text):
    speech = gTTS(text, lang='en-uk',  slow=False)

    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)

    return audio_buffer

#quiz generator

def quiz_generator(images, difficulty):
    promt = f"""Generate 3 quizes based on the {difficulty}, make sure to use markdown where necessary"""
    restrictions = """Avoid unnecessary words and explanations and greetings and ending greetings.
    such as 'sure let me help you with that'. Be direct and no slangs no abbreviations, no vulgar behaviours"""

    response = client.models.generate_content(
    model = "gemini-3-flash-preview",
    contents = [images, promt, restrictions]
    )
    return response.text