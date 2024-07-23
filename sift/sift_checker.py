from sift_encodings import sift_descriptors as sd
from sift_match import sift_face_recognition as sfr

descriptors1=sd("/home/hammad/python_workspace/SecureFaceMatch/test_images/people/Joe_Biden/Joe_Biden1.jpeg")

result=sfr("/home/hammad/python_workspace/SecureFaceMatch/test_images/people/Joe_Biden/Joe_Biden2.jpeg",descriptors1)

print(result)
