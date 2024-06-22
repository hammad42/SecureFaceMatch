import streamlit as st

picture = st.camera_input("Camera Input 2")

if picture:
    st.image(picture)

