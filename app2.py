import streamlit as st
import os
from PIL import Image
import subprocess
from streamlit_cropper import st_cropper

# Directory paths
upload_folder = "/home/hammad/python_workspace/SecureFaceMatch/images_databases/processing_zone"
os.makedirs(upload_folder, exist_ok=True)
processingzone_path = upload_folder
processedzone_path = '/home/hammad/python_workspace/SecureFaceMatch/images_databases/processed_zone'
database_file = '/home/hammad/python_workspace/SecureFaceMatch/database_encodings/dual_encodings.pkl'#/home/hammad/python_workspace/SecureFaceMatch/database_encodings/dual_encodings2.pkl
testing_image = '/home/hammad/python_workspace/SecureFaceMatch/images_databases/testing_image'

def save_uploaded_file(uploaded_file, folder, cropped_image):
    if uploaded_file is not None:
        if cropped_image is None:
            file_path = os.path.join(folder, uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
        else:
            file_path = os.path.join(folder,uploaded_file.name)
            cropped_image.save(file_path)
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

uploaded_file = st.file_uploader("Upload a file", type=["png", "jpg", "jpeg", "webp"])

if uploaded_file is not None:
    # Display the cropping interface
    st.sidebar.header("Cropper Options")
    realtime_update = st.sidebar.checkbox(label="Update in Real Time", value=True)
    box_color = st.sidebar.color_picker(label="Box Color", value='#0000FF')
    aspect_choice = st.sidebar.radio(label="Aspect Ratio", options=["1:1", "16:9", "4:3", "2:3", "Free"])
    aspect_dict = {
        "1:1": (1, 1),
        "16:9": (16, 9),
        "4:3": (4, 3),
        "2:3": (2, 3),
        "Free": None
    }
    aspect_ratio = aspect_dict[aspect_choice]

    img = Image.open(uploaded_file)
    if not realtime_update:
        st.write("Double click to save crop")
    
    # Get a cropped image from the frontend
    cropped_img_ = st_cropper(img, realtime_update=realtime_update, box_color=box_color, aspect_ratio=aspect_ratio)
    
    # Preview cropped image
    st.write("Preview")
    _ = cropped_img_.thumbnail((150, 150))
    st.image(cropped_img_)

    # Save the cropped image
    # cropped_file_path = os.path.join(upload_folder, "cropped_" + uploaded_file.name)
    # cropped_img.save(cropped_file_path)

if st.button('Enroll Face'):
    if uploaded_file is not None:
        file_path = save_uploaded_file(uploaded_file, upload_folder,cropped_img_)
        
        if file_path:
            st.success(f"File saved at {file_path}")
            image = Image.open(file_path)
            st.image(image, caption="Uploaded Image", use_column_width=True)
        
        command = [
            '/home/hammad/hello/bin/python3.10', 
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
        file_path = save_uploaded_file(uploaded_file, testing_image,cropped_img_)
        if file_path:
            st.success(f"File saved at {file_path}")
            image = Image.open(file_path)
            st.image(image, caption="Uploaded Image", use_column_width=True)
        
        command = [
            '/home/hammad/hello/bin/python3.10', 
            '/home/hammad/python_workspace/SecureFaceMatch/main.py', 
            file_path, 
            database_file
        ]
        output = run_subprocess(command)
        if output:
            st.text(output)
else:
    st.write('The button was not clicked.')
