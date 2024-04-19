import pickle

def read_pickle(filename):
    """
    filename(str): name of file which contains encoodings of all pictures eg: face_encodings.pkl
    """
    try:
        with open(filename,'rb') as file:
            loaded_data = pickle.load(file)
        return loaded_data
    except FileNotFoundError:
        print("Error: The specified pickle file was not found.")
        return "FileNotFoundError"
    except pickle.PickleError as e:
        print(f"Error while unpickling: {e}")   
        return "PicklingError"
    

if __name__=="__main__":
    print(read_pickle("E:/study/thesis/Practical data/workspace/SecureFaceMatch/database encodings/face_encodings.pkl"))
