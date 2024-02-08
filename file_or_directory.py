import os

def checking_file_or_directory(path):

    if os.path.isfile(path):
        print(f"{path} is a file.")
        return "file"
    elif os.path.isdir(path):
        print(f"{path} is a folder.")
        return "folder"
    else:
        print(f"{path} is neither a file nor a directory.")
        return "nothing"
if __name__=="__main__":
    print(checking_file_or_directory(r"E:\study\thesis\Practical_data\workspace\SecureFaceMatch\images_databases\processing_zone\Aishwarya Rai.jpeg"))
