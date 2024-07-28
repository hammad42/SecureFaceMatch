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
save_image(img_with_keypoints, "initial_keypoints.png")

# Function to assign orientations to keypoints
def assign_orientations(keypoints, img, sigma=1.6, num_bins=36, threshold=0.8):
    refined_keypoints = []

    for kp in keypoints:
        x, y = kp.pt
        octave = kp.octave & 255
        layer = (kp.octave >> 8) & 255
        k = np.power(2, octave + layer / num_bins)
        sigma_scaled = sigma * k
        if sigma_scaled < 0.1:
            sigma_scaled = 0.1  # Ensure sigma_scaled is positive and reasonable
        kernel_size = int(6 * sigma_scaled + 1)  # Ensure kernel size is positive and odd
        if kernel_size % 2 == 0:
            kernel_size += 1

        img_blurred = cv2.GaussianBlur(img, (kernel_size, kernel_size), sigma_scaled)

        # Compute gradients around the keypoint
        grad_x = cv2.Sobel(img_blurred, cv2.CV_64F, 1, 0, ksize=3)
        grad_y = cv2.Sobel(img_blurred, cv2.CV_64F, 0, 1, ksize=3)
        magnitude = np.sqrt(grad_x**2 + grad_y**2)
        orientation = np.arctan2(grad_y, grad_x) * 180 / np.pi

        # Create the orientation histogram
        hist = np.zeros(num_bins)
        radius = int(3 * sigma_scaled)
        for i in range(-radius, radius + 1):
            for j in range(-radius, radius + 1):
                if x + i < 0 or x + i >= img.shape[1] or y + j < 0 or y + j >= img.shape[0]:
                    continue
                bin_idx = int((orientation[int(y + j), int(x + i)] + 180) / 360 * num_bins) % num_bins
                hist[bin_idx] += magnitude[int(y + j), int(x + i)]

        # Find the dominant orientation
        dominant_orientation = np.argmax(hist)
        kp.angle = dominant_orientation * 360 / num_bins

        # Add the refined keypoint to the list
        refined_keypoints.append(kp)

        # Check for additional orientations
        for bin_idx, val in enumerate(hist):
            if bin_idx != dominant_orientation and val > threshold * hist[dominant_orientation]:
                new_kp = cv2.KeyPoint(x, y, kp.size, bin_idx * 360 / num_bins, kp.response, kp.octave, kp.class_id)
                refined_keypoints.append(new_kp)

    return refined_keypoints

# Assign orientations to keypoints
refined_keypoints = assign_orientations(keypoints, img)

# Draw refined keypoints on the image
img_with_refined_keypoints = cv2.drawKeypoints(img, refined_keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
save_image(img_with_refined_keypoints, "refined_keypoints.png")

# Compare the number of keypoints before and after refinement
print(f"Initial keypoints: {len(keypoints)}")
print(f"Refined keypoints: {len(refined_keypoints)}")