# Low-Light Image Enhancement Using K-Means Clustering and Deep Learning

## Overview

This project is a web-based Low-Light Image Enhancement system that improves the visibility and quality of poorly illuminated images using a hybrid Machine Learning and Deep Learning approach.

The system first applies K-Means clustering to identify image regions with different brightness levels and performs adaptive brightness enhancement. The enhanced image is then passed through a Convolutional Neural Network (CNN) trained to further improve image quality and illumination.

A Flask web application is provided for easy image upload and enhancement.

---

## Features

* Upload low-light images through a web interface
* K-Means based adaptive brightness enhancement
* CNN-based image enhancement
* Real-time image processing
* User-friendly Flask application
* Supports image visualization before and after enhancement

---

## Technologies Used

* Python
* Flask
* TensorFlow / Keras
* OpenCV
* NumPy
* Scikit-learn
* HTML/CSS

---

## Project Structure

```text
ML_FinalProject/
│
├── app.py
├── preprocess.py
├── predict.py
├── model.ipynb
├── model.h5
│
├── static/
│   ├── input.jpg
│   └── output.jpg
│
├── templates/
│   └── index.html
│
├── requirements.txt
└── README.md
```

---

## Workflow

1. User uploads a low-light image.
2. Image is resized and normalized.
3. K-Means clustering segments the image into brightness regions.
4. Adaptive enhancement is applied to dark regions.
5. Enhanced image is passed through the trained CNN model.
6. Final enhanced image is generated and displayed.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Low-light-image-enhancer.git
cd Low-light-image-enhancer
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

**Windows**

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

in your browser.

---

## Model

The project uses a trained Convolutional Neural Network stored in:

```text
model.h5
```

The model predicts enhanced image outputs from K-Means preprocessed low-light images.

---

## Dataset

The model was trained using low-light image datasets containing paired low-light and normal-light images.

Due to dataset size limitations, the dataset is not included in this repository.

---

## Future Improvements

* Real-time video enhancement
* GAN-based image enhancement
* Mobile application deployment
* Cloud deployment using AWS or Azure
* Advanced image quality evaluation metrics

---

## Author

Sanjay M

