import cv2
import matplotlib.pyplot as plt
"""
This code is used to  detect face from images 
input is image path we provide link of input image in this variable
(format slash is used to dig through child directory)
return iamge having a square on face

"""

imagePath = 'E:/one drive/OneDrive - cloud.neduet.edu.pk/study/thesis/Practical data/workspace/SecureFaceMatch/images_databases/backham4.jpeg'
img = cv2.imread(imagePath)
print(img.shape)
gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print(gray_image.shape)
face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
face = face_classifier.detectMultiScale(
    gray_image, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40)# this parameter needs to change according to camera
)
for (x, y, w, h) in face:
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 4)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.figure(figsize=(20,10))
plt.imshow(img_rgb)
plt.axis('off')
plt.show()
