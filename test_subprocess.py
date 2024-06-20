# main_app.py
import subprocess

# Define the arguments
known_image_path = "/home/hammad/thesis/SecureFaceMatch-main/images_databases/testing_image/Untitled.jpeg"
directory_path = "/home/hammad/thesis/SecureFaceMatch-main/database_encodings/encodings.pkl"

# Run the face_match.py script with arguments
result = subprocess.run(
    ['/home/hammad/hello/bin/python3.12', '/home/hammad/thesis/SecureFaceMatch-main/main.py', known_image_path, directory_path],
    capture_output=True,
    text=True
)

# Print the output of the script
print(result.stdout)
