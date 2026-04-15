import streamlit as st
from PIL import Image
from api_call import note_generator, audio_transcription, quiz_generator


st.title('Note Summery and Quiz Generator')
st.markdown('Upload upto 3 images Note summery and quizzes')
st.divider()

with st.sidebar:
    st.header('Controls')

    #images uploader
    images = st.file_uploader(
        'Upload the photos of your note',
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )
    if images:
        if len(images)>3:
            st.error('Please upload at most 3 images')
        else:
            st.subheader('Uploaded images')
            col = st.columns(len(images))
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)
    #difficulty
    selected_option = st.selectbox(
        'Enter the difficulty of the quiz',
        ('Easy','Medium','Hard'),
        index = None
    )

    
    pressed = st.button('Click the button to initiate ai', type='primary')



if pressed:
    if not images:
        st.error('You must upload 1 image')
    if not selected_option:
        st.error('You must select an option')
    
    if images and selected_option:
        #note
        pil_images =[Image.open(img) for img in images]

        with st.container(border=True):
            st.subheader('Your note')
            #the portion below will be replaced by API call
            with st.spinner('Ai is writing notes for you'):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #audio transcript
        with st.container(border=True):
            st.subheader('Audio Transcipt of the note')
            #the portion below will be replaced by API call
            with st.spinner('Ai is writing notes for you'):
                patterns =  '#*/`\[]'
                for p in patterns:
                    generated_notes = generated_notes.replace(p, "")

                audio = audio_transcription(generated_notes)
                st.audio(audio)


        #quiz
        with st.container(border=True):
            st.subheader(f'❓Quizes ({selected_option}) Level')
            #the portion below will be replaced by API call

            with st.spinner('Ai is writing notes for you'):
                generated_notes = note_generator(pil_images)
                st.markdown(quiz_generator(pil_images,selected_option))
