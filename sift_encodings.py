import cv2

def sift_descriptors(image_path):
    """
    Extracts SIFT descriptors from a given image.

    Parameters:
    image_path (str): The file path to the image.

    Returns:
    np.ndarray: The descriptors extracted from the image, or None if the image could not be processed.
    """
    # Read the image in grayscale
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    if img is None:
        print(f"Error: Unable to load image from path: {image_path}")
        return None
    
    # Initialize SIFT detector
    sift = cv2.SIFT_create()
    
    # Detect keypoints and compute descriptors
    keypoints, descriptors = sift.detectAndCompute(img, None)
    
    if descriptors is None:
        print(f"Error: No descriptors found in the image: {image_path}")
    
    return descriptors

# Example usage
image_path = "/home/hammad/python_workspace/SecureFaceMatch/test_images/people/Joe_Biden/Joe_Biden2.jpeg"
descriptors = sift_descriptors(image_path)

if descriptors is not None:
    print(descriptors)
else:
    print("No descriptors could be extracted.")
