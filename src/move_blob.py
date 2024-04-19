import shutil

def move(source_path,destination_path):
    try:

        shutil.move(source_path, destination_path)

        print(f"File moved from {source_path} to {destination_path}")

    except FileNotFoundError:
        print("Source file not found!")

    except Exception as e:
        print(f"An error occurred: {e}")
if __name__=="__main__":        
    source_path = 'E:/study/thesis/Practical data/workspace/SecureFaceMatch/test/abc.txt'
    destination_path = 'E:/study/thesis/Practical data/workspace/SecureFaceMatch/test2/test'
    move(source_path,destination_path)