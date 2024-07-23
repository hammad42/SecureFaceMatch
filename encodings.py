import face_recognition
import os
import src.pickle_read as read
import src.pickle_write as write
from src.move_blob import move
import logging
import time
import argparse
from src.file_or_directory import checking_file_or_directory
from src.sift_encodings import sift_descriptors

def encoding():
    #procesing zone path is actual jpg file which need to iclude ddatabse encoding 
    #database file is the link of encodings file .pkl

    logs_folder = "/home/hammad/python_workspace/SecureFaceMatch/encodings_logs"
    ### need to implement try and except
    if not os.path.exists(logs_folder):
        os.makedirs(logs_folder)
    ### need to implement try and except
    timestamp = time.strftime("%Y%m%d%H%M%S")
    log_file_path = os.path.join(logs_folder, f"encodings_{timestamp}.txt")
    logging.basicConfig(filename=log_file_path, level=logging.INFO, format='%(asctime)s - %(levelname)s: %(message)s')
    start_time = time.time()

    logging.info("STEP 1 --------->   Extracting arguments.")
    print("STEP 1 --------->   Extracting arguments.")
    try:
        parser = argparse.ArgumentParser(description='This file is used to create encodings for new peoples to add in database.')
        parser.add_argument('processingzone_path', help='Input the path of folder which contains original files which need to encode')
        parser.add_argument('processedzone_path', help='Input the path of folder where all original files moves after processing')
        parser.add_argument('database_file', help='Input the path of database file in which encodings need to append')
        args = parser.parse_args()
        processingzone_path=args.processingzone_path #this shouls be directory
        if checking_file_or_directory(processingzone_path)=="folder":
            print("STEP 1a --------->   processing zone is a folder.")
            logging.info("STEP 1a --------->   processing zone is a folder.")
        else:
            print("STEP 1a --------->   processing zone is not a folder. Kindly input processing zone folder name.")
            logging.info("STEP 1a --------->   processing zone is not a folder. Kindly input processing zone folder name.")
            return "processing zone is not a folder"
        processedzone_path=args.processedzone_path #this shouls be directory
        if checking_file_or_directory(processedzone_path)=="folder":
            print("STEP 1a --------->   processed zone is a folder.")
            logging.info("STEP 1a --------->   processed zone is a folder.")
        else:
            print("STEP 1a --------->   processed zone is not a folder. Kindly input processed zone folder name.")
            logging.info("STEP 1a --------->   processed zone is not a folder. Kindly input processed zone folder name.")
            return "processed zone is not a folder"
        

        database_file=args.database_file #this should be a file
        if checking_file_or_directory(database_file)=="file" and database_file.endswith(".pkl"):
            print("STEP 1a --------->   encodings is a file.")
            logging.info("STEP 1a --------->   encodings is a file.")
            file_empty=False
        else:
            if checking_file_or_directory(database_file)=="folder":
                print("STEP 1a --------->   encodings is not a file. Kindly input encodings file name.")
                logging.info("STEP 1a --------->   encodings is not a file. Kindly input encodings file name.")
                return 
            elif os.path.exists(database_file)!= True:
                database_file = input("you entered a file which is not pickel. input fully qualified name of file with its directory which is pickel ")
                with open(database_file, 'wb') as f:
                    pass  # This line does nothing, effectively creating an empty file
                file_empty=True
                print("STEP 1a --------->   empty pickel file created.")
                logging.info("STEP 1a --------->  empty pickel file created.")
                if checking_file_or_directory(database_file)=="file" and database_file.endswith(".pkl"): #if keyboared intrupts here code will continue to run its  a bug
                    print("STEP 1a --------->   encodings is a file.")
                    logging.info("STEP 1a --------->   encodings is a file.")
                else:
                    print("STEP 1a --------->   failed to enter right file name.")
                    logging.info("STEP 1a --------->   failed to enter right file name.")
                    return
            else:
                print("STEP 1a --------->   only takes pickel file.")
                logging.info("STEP 1a --------->   only takes pickel file.")
                return




    except argparse.ArgumentError as e:
        print(f"Error parsing command-line arguments: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    
    logging.info("STEP 2 --------->   checking files in processing zone.")
    print("STEP 2 --------->   checking files in processing zone.")
    database_list= os.listdir(processingzone_path)

    print(database_list)
    logging.info(f"Files found in processing zone --------->   {database_list}")
    dictt={}
    if len(database_list)>0:
        for image in database_list:
            image_path=fr"{processingzone_path}/{image}"
            try:
                logging.info(f"STEP 3 --------->   Generating encodings for {image_path}.")
                print(f"STEP 3 --------->   Generating encodings for {image_path}.")
                database=face_recognition.load_image_file(image_path)
                unknown_encoding = face_recognition.face_encodings(database)[0]
                # Add the encoding to the dictionary
                image=image.split(".")[0]
                #encodings from sift features added here 
                #sift_descriptors(image_path)
                dictt[image] = [unknown_encoding,sift_descriptors(image_path)] # face encodings saving as value of a dictionary while image is name of file
                
            except Exception as e:
                print(f"Error: {e}. An unexpected error occurred.")
                exit(1)
    else:
        print("There is no file in processing zone")
        logging.info("There is no files inside processsing zone")
        print(f"Logs are available in: {log_file_path}")

        return "There is no file in processing zone"
    
    logging.info("STEP 4 --------->   reading pickle file in database.")
    print("STEP 4 --------->   reading pickle file in database.")
    if file_empty==True:
        database_data={}
    else:
        database_data=read.read_pickle(database_file)
        
    
    if isinstance(database_data,str):
        print("There is no file in database contains encodings.")
        logging.info("STEP 4A --------->   There is no file in database contains encodings.")
        print("STEP 4A --------->   There is no file in database contains encodings.")
        logging.info("Creating file...")
        print("Creating file...")
        database_data={}
    else:
        pass
        

    logging.info("STEP 5 --------->   updating pickle files.")
    print("STEP 5 --------->   updating pickle files.")
    database_data.update(dictt)# updating data dictt contains new data
    logging.info("STEP 6 --------->   Dumping pickle files in database.")
    print("STEP 6 --------->   Dumping pickle files in database.")
    write.write_pickle(database_file,database_data)
    for file_ in database_list:
        processedzone_path_image=fr"{processedzone_path}/{file_}"
        move(f"{processingzone_path}/{file_}",processedzone_path_image)



    end_time = time.time()
    elapsed_time = end_time - start_time
    logging.info(f"Execution time: {elapsed_time} seconds")
    print(f"Logs are available in: {log_file_path}")
    
    
        

# if __name__=='__main__': 
    # directory_path=r"E:/study/thesis/Practical data/workspace/SecureFaceMatch/images_databases/processing zone"
    # database_file=r"E:/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"
    # processedzone_path=r"E:/study/thesis/Practical_data/workspace/SecureFaceMatch/images_databases/processed_zone"

encoding()    

