import face_recognition
import os
import time
import pickle
import logging
import time


def face_match(known_image_path, directory_path):
    logs_folder = "logs"
    if not os.path.exists(logs_folder):
        os.makedirs(logs_folder)
    # Set up logging
    timestamp = time.strftime("%Y%m%d%H%M%S")
    log_file_path = os.path.join(logs_folder, f"face_match_log_{timestamp}.txt")
    logging.basicConfig(filename=log_file_path, level=logging.INFO, format='%(asctime)s - %(levelname)s: %(message)s')

    # Record the start time
    start_time = time.time()
    
    try:
        # Load known image
        logging.info("STEP 1 --------->   Taking encoding for an object")
        known_image = face_recognition.load_image_file(known_image_path)
        known_encoding = face_recognition.face_encodings(known_image)[0]
    except FileNotFoundError as e:
        logging.error(f"Error: {e}. Make sure the file paths are correct for testing object.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)
    except Exception as e:
        logging.error(f"Error: {e}. An unexpected error occurred.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)
    try:
        logging.info("STEP 2 --------->   Reading encodings from database")
        # Load encodings database
        with open(directory_path, 'rb') as encodings_file:
            encodings_database = pickle.load(encodings_file)
    except FileNotFoundError as e:
        logging.error(f"Error: {e}. Make sure the file paths for encoding database is correct.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)
    except Exception as e:
        logging.error(f"Error: {e}. An unexpected error occurred.")
        print(f"Logs are available in: {log_file_path}")
        exit(1)

    dictt = {}
    logging.info("STEP 3 --------->   Comparing testing object with our database")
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

directory_path = r"E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"
known_image_path = r"E:\one drive\OneDrive - cloud.neduet.edu.pk\study/thesis/Practical data/workspace/SecureFaceMatch/test images/backham2.jpeg"
recognized_person=face_match(known_image_path, directory_path)
print(recognized_person)
