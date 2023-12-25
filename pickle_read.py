import pickle

def read_pickle(filename):
    """
    filename(str): name of file which contains encoodings of all pictures eg: face_encodings.pkl
    """
    try:
        with open(filename,'rb') as file:
            loaded_data = pickle.load(file)
    except FileNotFoundError:
        print("Error: The specified pickle file was not found.")
    except pickle.PickleError as e:
        print(f"Error while unpickling: {e}")   
    return loaded_data

if __name__=="__main__":
    print(read_pickle("E:/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"))
