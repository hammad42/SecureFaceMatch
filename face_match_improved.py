import face_recognition
import os
import time
import pickle

def face_match(known_image_path,directory_path):

    # Record the start time
    start_time = time.time()


    try:
        # Load known image
        known_image = face_recognition.load_image_file(known_image_path)
        known_encoding = face_recognition.face_encodings(known_image)[0]
        
        # Load encodings database
        with open(directory_path, 'rb') as encodings_file:
            encodings_database = pickle.load(encodings_file)
    except FileNotFoundError as e:
        print(f"Error: {e}. Make sure the file paths are correct.")
        exit(1)
    except Exception as e:
        print(f"Error: {e}. An unexpected error occurred.")
        exit(1)

    dictt = {}
    for image in encodings_database:
        try:
            # print(f"Checking image for: {image}.")

            # Compare faces
            results = face_recognition.compare_faces([known_encoding], encodings_database[image])
            dictt[image] = results
        except Exception as e:
            print(f"Error comparing faces for {image}: {e}")

    # Extract keys where the value is True
    true_keys = [key for key, value in dictt.items() if value[0]]

    print("True keys:", true_keys)

    # Record the end time
    end_time = time.time()
    # Calculate the elapsed time
    elapsed_time = end_time - start_time
    # Print the elapsed time
    print(f"Execution time: {elapsed_time} seconds")


directory_path = r"E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"
known_image_path = r"E:\one drive\OneDrive - cloud.neduet.edu.pk\study/thesis/Practical data/workspace/SecureFaceMatch/test images/bill_gates.jpeg"
face_match(known_image_path,directory_path)
