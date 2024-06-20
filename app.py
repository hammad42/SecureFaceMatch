import streamlit as st
import os
from PIL import Image

import subprocess

# Directory paths
upload_folder = "/home/hammad/python_workspace/SecureFaceMatch/images_databases/processing_zone"
os.makedirs(upload_folder, exist_ok=True)
processingzone_path=upload_folder
processedzone_path='/home/hammad/python_workspace/SecureFaceMatch/images_databases/processed_zone'
database_file='/home/hammad/python_workspace/SecureFaceMatch/database_encodings/encodings.pkl'



# Assume the following functions are defined in your scripts
# from main import enroll_face
# from encodings import generate_encodings

def save_uploaded_file(uploaded_file, folder):
    if uploaded_file is not None:
        file_path = os.path.join(folder, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        return file_path
    return None

st.title("Face Management App")

uploaded_file = st.file_uploader("Upload a file", type=["png", "jpg", "jpeg","webp"])
if uploaded_file is not None:
    file_path = save_uploaded_file(uploaded_file, upload_folder)
    if file_path:
        st.success(f"File saved at {file_path}")
        image = Image.open(file_path)
        st.image(image, caption="Uploaded Image", use_column_width=True)

# Create a button in the Streamlit app
if st.button('Enroll Face'):
    result = subprocess.run(
    ['/home/hammad/hello/bin/python3.12', '/home/hammad/thesis/SecureFaceMatch-main/encodings.py', processingzone_path, processedzone_path,database_file],
    capture_output=True,
    text=True
    )

    # Print the output of the script
    print(result.stdout)

elif st.button('Recognize Face'):
    print("Face Recognized")
else:
    st.write('The button was not clicked.')
