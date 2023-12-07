import face_recognition
import os
import time
import pickle
# Record the start time
start_time = time.time()
directory_path=r"E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"
known_image = face_recognition.load_image_file(r"E:\one drive\OneDrive - cloud.neduet.edu.pk\study/thesis/Practical data/workspace/SecureFaceMatch/test images/Will Smith.jpg")
known_encoding = face_recognition.face_encodings(known_image)[0]
with open(directory_path,'rb') as encodings:
    encodings_database=pickle.load(encodings)

dictt={}
for image in encodings_database:
    print(f"checking image for:{image}.")

    results = face_recognition.compare_faces([known_encoding], encodings_database[image])
    dictt[image]=results
print(dictt)
# Record the end time
end_time = time.time()
# Calculate the elapsed time
elapsed_time = end_time - start_time
# Print the elapsed time
print(f"Execution time: {elapsed_time} seconds")





