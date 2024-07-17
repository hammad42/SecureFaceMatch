import cv2
import numpy as np

def sift_face_recognition(img1_path, img2_path):
    # Load images in grayscale
    img1 = cv2.imread(img1_path, cv2.IMREAD_GRAYSCALE)
    img2 = cv2.imread(img2_path, cv2.IMREAD_GRAYSCALE)

    if img1 is None or img2 is None:
        print("Error loading images!")
        return

    # Initialize SIFT detector
    sift = cv2.SIFT_create()

    # Detect keypoints and descriptors
    keypoints1, descriptors1 = sift.detectAndCompute(img1, None)
    keypoints2, descriptors2 = sift.detectAndCompute(img2, None)

    # Create BFMatcher object
    bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)

    # Match descriptors using k nearest neighbour
    knn_matches = bf.knnMatch(descriptors1, descriptors2, k=2)

    # Apply Lowe's ratio test
    good_matches = []
    for m,n in knn_matches:
        if m.distance < 0.75 * n.distance:
            good_matches.append(m)

    # Proceed with Homography if good matches are found
    if len(good_matches) > 10:
        src_pts = np.float32([ keypoints1[m.queryIdx].pt for m in good_matches ]).reshape(-1,1,2)
        dst_pts = np.float32([ keypoints2[m.trainIdx].pt for m in good_matches ]).reshape(-1,1,2)

        # Compute Homography
        M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        matchesMask = mask.ravel().tolist()

        # Draw inliers
        draw_params = dict(matchColor = (0,255,0), singlePointColor = None, matchesMask = matchesMask, flags = 2)
        result = cv2.drawMatches(img1, keypoints1, img2, keypoints2, good_matches, None, **draw_params)
        print(len(good_matches))
        # Display results
        # cv2.imshow('Result', result)
        # cv2.waitKey(0)
        # cv2.destroyAllWindows()
    else:
        print("Not enough matches are found - {}/{}".format(len(good_matches), 10))





# Paths to the images
img1_path = '/home/hammad/python_workspace/SecureFaceMatch/images_databases/testing_image/Untitled2.jpeg'
img2_path = '/home/hammad/python_workspace/SecureFaceMatch/images_databases/testing_image/Virat3.jpeg'

sift_face_recognition(img1_path, img2_path)