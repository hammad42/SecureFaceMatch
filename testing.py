import os
import logging
import time
import subprocess
timestamp = time.strftime("%Y%m%d%H%M%S")
test_images=r"E:\study\thesis\Practical_data\workspace\SecureFaceMatch\test_images"
logs_folder = "testing_logs"
log_file_path = os.path.join(logs_folder, f"testing_{timestamp}.txt")
logging.basicConfig(filename=log_file_path, level=logging.INFO, format='%(asctime)s - %(levelname)s: %(message)s')



celebrity_folders=os.listdir(test_images)
for celebrity_file in celebrity_folders:
    for celebrity in os.listdir(test_images+"\\"+celebrity_file):
        command=[]
        print(celebrity)
        
        arg1="e:/study/thesis/Practical_data/workspace/SecureFaceMatch/face_compare/Scripts/python.exe"
        arg2="e:/study/thesis/Practical_data/workspace/SecureFaceMatch/main.py"
        arg3="E:/study/thesis/Practical_data/workspace/SecureFaceMatch/test_images/{}/{}".format(celebrity_file,celebrity)
        arg4="E:/study/thesis/Practical_data/workspace/SecureFaceMatch/database_encodings/encodings.pkl"
        command=[arg1,arg2,arg3,arg4]
        logging.info(command)
        logging.info(celebrity)
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # Check if the command was successful
        if result.returncode == 0:
            logging.info("Command executed successfully.")
            logging.info("Output: %s", result.stdout.decode('utf-8'))
        else:
            logging.info("Error executing the command:")
            logging.info("Error message: %s", result.stderr.decode('utf-8'))


