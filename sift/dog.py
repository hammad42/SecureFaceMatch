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

# # Initialize SIFT detector
# sift = cv2.SIFT_create()

# # Detect SIFT keypoints and compute descriptors
# keypoints, descriptors = sift.detectAndCompute(img, None)

# # Draw keypoints on the image
# img_with_keypoints = cv2.drawKeypoints(img, keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

# # Save the original image and the image with keypoints
# save_image(img, "/home/hammad/python_workspace/SecureFaceMatch/sift/spoon_rortated2.png")
# save_image(img_with_keypoints, "/home/hammad/python_workspace/SecureFaceMatch/sift/spoon_rortated_dog.png")

# Manual construction of scale-space and DoG for visualization
def create_scale_space(img, num_octaves=4, num_scales=5, sigma=1.6):
    scale_space = []
    for octave in range(num_octaves):
        octave_imgs = []
        for scale in range(num_scales):
            k = 2**(scale/num_scales)
            sigma_scaled = sigma * k
            img_blurred = cv2.GaussianBlur(img, (0, 0), sigma_scaled)
            octave_imgs.append(img_blurred)
        scale_space.append(octave_imgs)
        img = cv2.pyrDown(img)
    return scale_space

def compute_dog(scale_space):
    dog_space = []
    for octave in scale_space:
        octave_dogs = []
        for i in range(1, len(octave)):
            dog = cv2.subtract(octave[i], octave[i - 1])
            octave_dogs.append(dog)
        dog_space.append(octave_dogs)
    return dog_space

# Create scale-space and DoG
scale_space = create_scale_space(img)
dog_space = compute_dog(scale_space)

# Save some images from scale-space and DoG
for i, octave in enumerate(scale_space):
    for j, img in enumerate(octave):
        if i == 0 and j < 3:  # Save only the first few images for brevity
            save_image(img, f"scale_space_octave_{i+1}_scale_{j+1}.png")

for i, octave in enumerate(dog_space):
    for j, dog in enumerate(octave):
        if i == 0 and j < 2:  # Save only the first few images for brevity
            save_image(dog, f"dog_octave_{i+1}_scale_{j+1}.png")
