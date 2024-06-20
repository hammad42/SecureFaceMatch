import face_recognition
import os
import time
from src.pickle_read import read_pickle as read
import logging
import argparse

def face_match():
    logs_folder = "/home/hammad/thesis/SecureFaceMatch-main/logs"
    if not os.path.exists(logs_folder):
        os.makedirs(logs_folder)
    # Set up logging
    timestamp = time.strftime("%Y%m%d%H%M%S")
    log_file_path = os.path.join(logs_folder, f"face_match_log_{timestamp}.txt")
    logging.basicConfig(filename=log_file_path, level=logging.INFO, format='%(asctime)s - %(levelname)s: %(message)s')

    # Record the start time
    start_time = time.time()
    
    logging.info("STEP 1 --------->   Extracting arguments.")
    try:
        parser = argparse.ArgumentParser(description='This file is used to Recognize person in image.')
        parser.add_argument('known_image_path', help='Input the path of which needs to recognize')
        parser.add_argument('directory_path', help='Input the path where encodings file is present')

        args = parser.parse_args()
        known_image_path=args.known_image_path
        directory_path=args.directory_path
        #print("directory_path:", directory_path)

    except argparse.ArgumentError as e:
        print(f"Error parsing command-line arguments: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    
    
    try:
        # Load known image
        logging.info("STEP 2 --------->   Taking encoding for an object")
        known_image = face_recognition.load_image_file(known_image_path)
        known_encoding = face_recognition.face_encodings(known_image)[0]
    except FileNotFoundError as e:
        logging.error(f"Error: {e}. Make sure the file paths are correct for testing object.")
        print(f"Error: {e}. Make sure the file paths are correct for testing object.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)
    except Exception as e:
        logging.error(f"Error: {e}. An unexpected error occurred.")
        print(f"Error: {e}. An unexpected error occurred.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)
    try:
        logging.info("STEP 3 --------->   Reading encodings from database")
        # Load encodings database
        # print("directory_path:", directory_path)
        # print("#########")
        encodings=read(directory_path) 
        if isinstance(encodings, str):
            logging.error(f"we have error in pickel file: {directory_path} may be its directory incorrect or error in pickeling file")
            print(f"we have error in pickel file: {directory_path} may be its directory incorrect or error in pickeling file")
            return "we have error in pickel file may be its directory incorrect or error in pickeling file"
        else:    
            encodings_database = encodings
    except FileNotFoundError as e:
        logging.error(f"Error: {e}. Make sure the file paths for encoding database is correct.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)
    except Exception as e:
        logging.error(f"Error: {e}. An unexpected error occurred.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)

    dictt = {}
    logging.info("STEP 4 --------->   Comparing testing object with our database")
    for image in encodings_database:
        try: 
            # Compare faces
            results = face_recognition.compare_faces([known_encoding], encodings_database[image])
            dictt[image] = results
        except Exception as e:
            logging.error(f"Error comparing faces for {image}: {e}")
            print(f"Logs are available in: {log_file_path}")

    # Extract keys where the value is True
    true_keys = [key for key, value in dictt.items() if value[0]]
    logging.info("True keys: %s", true_keys)

    # Record the end time
    end_time = time.time()
    # Calculate the elapsed time
    elapsed_time = end_time - start_time
    logging.info(f"Execution time: {elapsed_time} seconds")

    # Log the name of the input file
    logging.info(f"Input file: {known_image_path}")

    # Print a message indicating that the log file has been created
    print(f"Logs are available in: {log_file_path}")

    return true_keys

# directory_path = r"E:/study/thesis/Practical_data/workspace/SecureFaceMatch/database_encodings/face_encodings.pkl"
# known_image_path = r"E:/study/thesis/Practical_data/workspace/SecureFaceMatch/test_images/abc.jpg"
#e:/study/thesis/Practical_data/workspace/SecureFaceMatch/face_compare/Scripts/python.exe e:/study/thesis/Practical_data/workspace/SecureFaceMatch/main.py "E:\study\thesis\Practical_data\workspace\SecureFaceMatch\test_images\Morgan Freeman\Morgan Freeman2.jpeg" "E:\study\thesis\Practical_data\workspace\SecureFaceMatch\database_encodings\encodings.pkl"
print(face_match())