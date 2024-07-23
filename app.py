import streamlit as st
import os
from PIL import Image
import subprocess

# Directory paths
upload_folder = "/home/hammad/python_workspace/SecureFaceMatch/images_databases/processing_zone"
os.makedirs(upload_folder, exist_ok=True)
processingzone_path=upload_folder
processedzone_path='/home/hammad/python_workspace/SecureFaceMatch/images_databases/processed_zone'
database_file='/home/hammad/python_workspace/SecureFaceMatch/database_encodings/dual_encodings.pkl'
testing_image='/home/hammad/python_workspace/SecureFaceMatch/images_databases/testing_image'



def save_uploaded_file(uploaded_file, folder):
    if uploaded_file is not None:
        file_path = os.path.join(folder, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        return file_path
    return None

def run_subprocess(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        st.success("Process completed successfully.")
        return result.stdout
    except subprocess.CalledProcessError as e:
        st.error(f"An error occurred: {e.stderr}")
        return None
    
st.title("Face Management App")

uploaded_file = st.file_uploader("Upload a file", type=["png", "jpg", "jpeg","webp"])





if st.button('Enroll Face'):

    
    if uploaded_file is not None:
        file_path = save_uploaded_file(uploaded_file, upload_folder)
        if file_path:
            st.success(f"File saved at {file_path}")
            image = Image.open(file_path)
            st.image(image, caption="Uploaded Image", use_column_width=True)

    command = [
        '/home/hammad/hello/bin/python3.12', 
        '/home/hammad/python_workspace/SecureFaceMatch/encodings.py', 
        processingzone_path, 
        processedzone_path,
        database_file
    ]
    output = run_subprocess(command)
    if output:
        st.text(output)

elif st.button('Recognize Face'):

    if uploaded_file is not None:
        file_path = save_uploaded_file(uploaded_file, testing_image)
        if file_path:
            st.success(f"File saved at {file_path}")
            image = Image.open(file_path)
            st.image(image, caption="Uploaded Image", use_column_width=True)


    command = [
        '/home/hammad/hello/bin/python3.12', 
        '/home/hammad/python_workspace/SecureFaceMatch/main.py', 
        file_path, 
        database_file
    ]
    output = run_subprocess(command)
    if output:
        st.text(output)
else:
    st.write('The button was not clicked.')
