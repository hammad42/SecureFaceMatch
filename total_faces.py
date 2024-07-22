from src.pickle_read import read_pickle as read

encodings=read("/home/hammad/python_workspace/SecureFaceMatch/database_encodings/encodings2.pkl") #Input the path where encodings file is present

print(len(encodings))

print(encodings.keys())