import face_recognition
import os
import time

"""
old code structure of face_match in which input image compared with images in databases and images in database are in jpg form it takes 10 times more time when we save encoding 
in different folder
"""
# Record the start time
start_time = time.time()
directory_path=r"E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/images_databases"
known_image = face_recognition.load_image_file(r"E:\one drive\OneDrive - cloud.neduet.edu.pk\study/thesis/Practical data/workspace/test images\Will Smith.jpg")
known_encoding = face_recognition.face_encodings(known_image)[0]
database_list= os.listdir(directory_path)
print(database_list)


dictt={}
for image in database_list:
    print(f"checking image for:{image}.")
    
    image_path=fr"{directory_path}/{image}"
    database=face_recognition.load_image_file(image_path)
    print(image)
    unknown_encoding = face_recognition.face_encodings(database)[0]
    results = face_recognition.compare_faces([known_encoding], unknown_encoding)
    dictt[image]=results
print(dictt)
# Record the end time
end_time = time.time()
# Calculate the elapsed time
elapsed_time = end_time - start_time
# Print the elapsed time
print(f"Execution time: {elapsed_time} seconds")





