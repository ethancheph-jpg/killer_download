import streamlit as st

URL = ''

password = st.text_input('password', type='password')

if password == 'killer':
    URL = ''
else:
    URL = ''

st.link_button(
    label='download',
    url=URL
    )
