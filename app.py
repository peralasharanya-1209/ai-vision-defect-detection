"""Local visual inspection demo using classical image processing."""
from pathlib import Path
import base64
import cv2
import numpy as np
from flask import Flask, render_template_string, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024
PAGE = Path(__file__).with_name("index.html").read_text(encoding="utf-8")


def inspect(image, sensitivity):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    smooth = cv2.GaussianBlur(gray, (5, 5), 0)
    # Local contrast highlights small marks against a smooth background.
    background = cv2.GaussianBlur(smooth, (31, 31), 0)
    contrast = cv2.absdiff(smooth, background)
    _, mask = cv2.threshold(contrast, sensitivity, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    output = image.copy()
    regions = []
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 15:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        regions.append({"x": x, "y": y, "width": w, "height": h, "area": round(area, 1)})
        cv2.rectangle(output, (x, y), (x+w, y+h), (30, 40, 240), 2)
    return output, regions


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    if request.method == "POST":
        upload = request.files.get("image")
        try:
            sensitivity = int(request.form.get("sensitivity", 20))
            if not 5 <= sensitivity <= 80 or not upload:
                raise ValueError("Choose an image and a sensitivity between 5 and 80.")
            image = cv2.imdecode(np.frombuffer(upload.read(), np.uint8), cv2.IMREAD_COLOR)
            if image is None:
                raise ValueError("The file could not be read as an image.")
            if max(image.shape[:2]) > 1600:
                scale = 1600 / max(image.shape[:2])
                image = cv2.resize(image, None, fx=scale, fy=scale)
            output, regions = inspect(image, sensitivity)
            ok, encoded = cv2.imencode(".jpg", output)
            if not ok:
                raise ValueError("Could not encode the result.")
            result = {"image": base64.b64encode(encoded).decode("ascii"), "regions": regions}
        except (ValueError, cv2.error) as exc:
            error = str(exc)
    return render_template_string(PAGE, result=result, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
