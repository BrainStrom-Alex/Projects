from flask import Flask, render_template, request, redirect, url_for, jsonify
import numpy as np
from PIL import Image
from collections import Counter


app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/edit", methods=["POST", "GET"])
def edit():
    file_name = request.files["user_image"]
    my_image = Image.open(file_name.stream).convert("RGB")
    img_array = np.array(my_image)

    img_size = img_array.shape
    pixel = []

    for i in range(img_size[0]):
        for j in range(img_size[1]):
            pixel.append(tuple(img_array[i, j, :]))

    frequency = Counter(pixel)
    total = len(frequency)

    top_10 = frequency.most_common(10)

    a = []
    for x in top_10:
        rgb_unit = x[0]
        freq = x[1]
        data = []
        tuple_data = []
        for i in rgb_unit:
            integer = int(i)
            data.append(integer)
        tuple_data.append(tuple(data))
        tuple_data.append(freq)
        a.append(tuple(tuple_data))

    color_hex_code = []
    for ind_tuple in a:
        color = "#"
        for ind_color in ind_tuple[0]:
            hex_color = hex(ind_color)[2:].zfill(2)
            color += hex_color
        color_hex_code.append(color)
    return jsonify({"colors": color_hex_code})

if __name__ == "__main__":
    app.run(debug=True)