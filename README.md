# SecureFaceMatch

## Overview

SecureFaceMatch is a facial recognition application that allows users to enroll new faces into a database and recognize faces from images. The application is built with Python and uses the `face_recognition` library for the core facial recognition functionality. It provides a simple web interface using Streamlit for easy interaction.

## Features

*   **Face Enrollment:** Add new faces to the database by uploading an image.
*   **Face Recognition:** Identify faces in an image by comparing them against the enrolled faces in the database.
*   **Web Interface:** A user-friendly web interface built with Streamlit for uploading images and viewing results.

## Project Structure

```
.
├── app.py              # The main Streamlit application file.
├── encodings.py        # Script to generate and save face encodings.
├── main.py             # Script to perform face recognition.
├── src/                # Source code for helper functions.
│   ├── pickle_read.py
│   └── pickle_write.py
├── images_databases/   # Directories for storing images.
│   ├── processing_zone/
│   ├── processed_zone/
│   └── testing_image/
├── database_encodings/ # Directory for storing the face encodings database.
├── logs/               # Directory for storing log files.
└── README.md           # This file.
```

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/SecureFaceMatch.git
    cd SecureFaceMatch
    ```

2.  **Install the dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```
    *Note: You may need to install `dlib` and its dependencies separately before installing `face_recognition`. Please refer to the official documentation for instructions.*

## Usage

1.  **Run the Streamlit application:**
    ```bash
    streamlit run app.py
    ```

2.  **Enroll a face:**
    -   Open the application in your web browser.
    -   Click the "Browse files" button to upload an image of the person you want to enroll.
    -   Click the "Enroll Face" button.

3.  **Recognize a face:**
    -   Open the application in your web browser.
    -   Click the "Browse files" button to upload an image of the person you want to recognize.
    -   Click the "Recognize Face" button.

## Dependencies

*   streamlit
*   face_recognition
*   Pillow

You can install all the dependencies using the `requirements.txt` file (if provided) or by installing them individually:
```bash
pip install streamlit face_recognition Pillow
```
