import cv2

def sift_face_recognition(img_path, descriptors_known):
    """
    img_path: path of image which needs to be predicted
    descriptors_known: descriptors or encodings of known image present in database pkl file
    """
    # Load images in grayscale
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    
    if img is None :
        print("Error loading images!")
        return

    # Initialize SIFT detector
    sift = cv2.SIFT_create()

    # Detect keypoints and descriptors
    keypoints, descriptors = sift.detectAndCompute(img, None)


    # Create BFMatcher object
    bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)

    # Match descriptors using k nearest neighbour
    knn_matches = bf.knnMatch(descriptors, descriptors_known, k=2)

    # Apply Lowe's ratio test
    good_matches = []
    for m,n in knn_matches:
        if m.distance < 0.8* n.distance:
            good_matches.append(m)

    return len(good_matches)


