import cv2
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread('/home/hammad/python_workspace/SecureFaceMatch/images_databases/processed_zone/DonaldTrump.jpeg')
if image is None:
    print("Error loading image")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Initialize SIFT detector
    sift = cv2.SIFT_create()

    # Detect SIFT features
    keypoints, descriptors = sift.detectAndCompute(gray, None)

    print(descriptors)

    # Draw keypoints on the image
    # output = cv2.drawKeypoints(gray, keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    # # Save the image with keypoints
    # plt.imshow(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))
    # plt.title("SIFT Features")
    # plt.savefig('/home/hammad/python_workspace/SecureFaceMatch/sift/output_faces.jpg')
    # print("Image saved successfully!")
