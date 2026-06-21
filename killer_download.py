import streamlit as st

URL = ''

password = st.text_input('password', type='password')

if password == 'killer':
    URL = 'https://drive.google.com/uc?export=download&id=1wme7V9inwjebW2sZCXdQcJh_2OwmWZBX'
else:
    URL = ''

st.link_button(
    label='download',
    url=URL
    )
