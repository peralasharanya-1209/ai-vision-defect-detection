# AI Vision Defect Detection Platform

A local computer vision prototype that highlights unusual surface contrast in product images for human review. The browser interface accepts an image and lets the user adjust the contrast threshold.

## Run

Install Python 3.11, then open a terminal in this folder.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5001 in your browser. Choose a product image and select Inspect image.

## How it works

OpenCV converts the image to grayscale and smooths noise. The program compares each pixel with a blurred local background, thresholds the contrast, and finds connected contours. It draws boxes around candidate regions and reports their positions.

## Limitations

This is a classical image processing prototype. It has no trained defect classifier. Edges, shadows and textured surfaces may be flagged. Use consistent lighting and review the output manually. Evaluate against labeled examples before claiming accuracy.
