def filter_sift(encodings: dict[str, list], prediction_from_face_recognition: list[str]) -> dict[str, any]:
    """
    Filters the given encodings dictionary to include only the keys present in the 
    prediction_from_face_recognition list and returns a dictionary with these keys and their 
    corresponding second elements from the value lists.
    
    Args:
        encodings (dict): A dictionary where keys are names and values are lists containing two elements.
        prediction_from_face_recognition (list): A list of names to filter the encodings dictionary.
        
    Returns:
        dict: A dictionary containing the filtered keys and their corresponding second elements from the value lists.
    """
    # Fetching the required values
    filtered_values = {key: value[1] for key, value in encodings.items() if key in prediction_from_face_recognition}
    return filtered_values

