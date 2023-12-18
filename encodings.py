import face_recognition
import os
import pickle
directory_path=r"E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/SecureFaceMatch/images_databases/processing zone"

database_list= os.listdir(directory_path)
print(database_list)
dictt={}
for image in database_list:
    image_path=fr"{directory_path}/{image}"
    database=face_recognition.load_image_file(image_path)
    unknown_encoding = face_recognition.face_encodings(database)[0]
    # Add the encoding to the dictionary
    dictt[image] = unknown_encoding
    output_file_path = "E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/database encodings/face_encodings.pkl"
    with open(output_file_path, 'wb') as file:
        pickle.dump(dictt, file)
print(f"Face encodings saved to {output_file_path}")
    
    
    
    

