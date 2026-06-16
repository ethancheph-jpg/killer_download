import streamlit as st

URL = ''

password = st.text_input('password', type='password')

if password == 'killer':
    URL = 'https://drive.google.com/uc?export=download&id=1eW2z-Jld0dWn7LyWelLt9kFgjhdUAwwK'
else:
    URL = ''

st.link_button(
    label='download',
    url=URL
    )
