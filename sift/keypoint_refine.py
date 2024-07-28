import cv2
import numpy as np
import matplotlib.pyplot as plt

def save_image(img, filename):
    plt.figure(figsize=(10, 10))
    plt.imshow(img, cmap='gray')
    plt.axis('off')
    plt.savefig(filename, bbox_inches='tight')
    plt.close()

# Load the image in grayscale
image_path = '/home/hammad/python_workspace/SecureFaceMatch/sift/spoon_rortated.jpeg'
img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# Initialize SIFT detector
sift = cv2.SIFT_create()

# Detect SIFT keypoints and compute descriptors
keypoints, descriptors = sift.detectAndCompute(img, None)

# Draw initial keypoints on the image
img_with_keypoints = cv2.drawKeypoints(img, keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

# Save the image with initial keypoints
save_image(img_with_keypoints, "/home/hammad/python_workspace/SecureFaceMatch/sift/spoon_rortated_initial.jpeg")

# Function to refine keypoints and discard unreliable ones
def refine_keypoints(keypoints, descriptors, img):
    refined_keypoints = []
    refined_descriptors = []
    
    for kp, desc in zip(keypoints, descriptors):
        # Check if the keypoint has low contrast or is along an edge
        response = kp.response
        octave = kp.octave & 255
        layer = (kp.octave >> 8) & 255
        
        # Threshold for low contrast and edge response
        if response < 0.03 or (octave > 3 and layer == 0):
            continue
        
        # Add the refined keypoint and descriptor to the list
        refined_keypoints.append(kp)
        refined_descriptors.append(desc)
    
    return refined_keypoints, np.array(refined_descriptors)

# Refine keypoints and discard unreliable ones
refined_keypoints, refined_descriptors = refine_keypoints(keypoints, descriptors, img)

# Draw refined keypoints on the image
img_with_refined_keypoints = cv2.drawKeypoints(img, refined_keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

# Save the image with refined keypoints
save_image(img_with_refined_keypoints, "/home/hammad/python_workspace/SecureFaceMatch/sift/spoon_rortated_refined_keypoints.png")

# Compare the number of keypoints before and after refinement
print(f"Initial keypoints: {len(keypoints)}")
print(f"Refined keypoints: {len(refined_keypoints)}")
