import streamlit as st

URL = 'https://drive.google.com/uc?export=download&id=1eW2z-Jld0dWn7LyWelLt9kFgjhdUAwwK'

password = st.text_input('password', type='password')

if password == 'killer':
    URL = ''
else:
    URL = ''

st.link_button(
    label='download',
    url=URL
    )
