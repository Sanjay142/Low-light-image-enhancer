from flask import Flask, request, render_template
import cv2 as cv
import os

# 🔥 NEW IMPORT (use pipeline instead of direct model)
from predict import enhance_image

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        file = request.files['image']

        # save uploaded image
        input_path = os.path.join("static", "input.jpg")
        file.save(input_path)

        # 🔥 USE NEW PIPELINE (ML + DL)
        result = enhance_image(input_path)

        # save output
        output_path = os.path.join("static", "output.jpg")
        cv.imwrite(output_path, result)

        return render_template("index.html",
                               input_img="input.jpg",
                               output_img="output.jpg")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)