import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

IMAGE_FOLDER = os.path.join(app.root_path, "static", "img")


def get_image_files():
    return sorted(
        filename
        for filename in os.listdir(IMAGE_FOLDER)
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    )


@app.route("/")
def index():
    return render_template("index.html", image_list=get_image_files())


@app.route("/img/<path:filename>")
def serve_image(filename):
    return send_from_directory(IMAGE_FOLDER, filename)


if __name__ == "__main__":
    app.run(debug=True)