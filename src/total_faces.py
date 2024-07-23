from pickle_read import read_pickle as read

encodings=read("database_encodings/test.pkl") #Input the path where encodings file is present

print(len(encodings))

print(encodings.keys())