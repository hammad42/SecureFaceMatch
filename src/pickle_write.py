import pickle

def write_pickle(filename,data_to_pickle):
    """
    filename: name of databse file
    data_to_pickle: data 
    
    """
    try:
        with open(filename,'wb') as file:
            pickle.dump(data_to_pickle,file)
        print("Data successfully written to "+filename)
    except pickle.PickleError as e:
        print(f"Error while pickling: {e}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__=="__main__":
    write_pickle("test.pkl",{'key':'value','numbers':[1,2,3,4,5]})