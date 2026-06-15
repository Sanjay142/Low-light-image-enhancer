import numpy as np
from tensorflow.keras.models import load_model
from preprocess import preprocess_image

# load trained CNN model
model = load_model("model.h5",compile=False)

def enhance_image(image_path):
    # preprocess (ML part)
    img = preprocess_image(image_path)

    # reshape for CNN
    img = np.expand_dims(img, axis=0)

    # predict (DL part)
    output = model.predict(img)[0]

    # convert back to image format
    output = (output * 255).astype("uint8")

    return output