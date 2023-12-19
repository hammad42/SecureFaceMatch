import face_recognition
import os
import pickle_read as read
import pickle_write as write
from move_blob import move

def encoding(processingzone_path,processedzone_path,database_file):
    #procesing zone path is actual jpg file which need to iclude ddatabse encoding 
    #database file is the link of encodings file .pkl
    
    database_list= os.listdir(processingzone_path)
    
    print(database_list)
    dictt={}
    if len(database_list)>0:
        for image in database_list:
            image_path=fr"{processingzone_path}/{image}"
            try:
                database=face_recognition.load_image_file(image_path)
                unknown_encoding = face_recognition.face_encodings(database)[0]
                # Add the encoding to the dictionary
                dictt[image] = unknown_encoding 
                processedzone_path_image=fr"{processedzone_path}/{image}"
                move(image_path,processedzone_path_image)
            except Exception as e:
                print(f"Error: {e}. An unexpected error occurred.")
                exit(1)
    else:
        print("There is no file in processing zone")
        return "There is no file in processing zone"
    database_data=read.read_pickle(database_file)
    database_data.update(dictt)
    write.write_pickle(database_file,database_data)
    
    
        

if __name__=='__main__': 
    directory_path=r"E:/study/thesis/Practical data/workspace/SecureFaceMatch/images_databases/processing zone"
    database_file=r"E:/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"
    processedzone_path=r"E:/study/thesis/Practical data/workspace/SecureFaceMatch/images_databases/processed zone"

    encoding(directory_path,processedzone_path,database_file)    

