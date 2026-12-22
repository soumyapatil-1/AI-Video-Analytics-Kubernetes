
from flask import Flask, render_template, request, send_from_directory
from ultralytics import YOLO
import cv2
import os
import uuid
import subprocess

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEO_DIR = os.path.join(BASE_DIR, "videos")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(VIDEO_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024

model = YOLO("yolov8n.pt")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    if "video" not in request.files:
        return "No video selected", 400

    file = request.files["video"]

    if not file.filename:
        return "Please select a video", 400

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in [".mp4", ".avi", ".mov", ".mkv"]:
        return "Unsupported video format", 400

    video_id = uuid.uuid4().hex[:8]
    input_name = video_id + extension
    output_name = video_id + "_processed.mp4"

    input_path = os.path.join(VIDEO_DIR, input_name)
    output_path = os.path.join(OUTPUT_DIR, output_name)
    temp_output_path = os.path.join(OUTPUT_DIR, video_id + "_temp.mp4")

    file.save(input_path)

    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        return "Could not open video", 400

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps <= 0 or width <= 0 or height <= 0:
        cap.release()
        return "Invalid video properties", 400

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(
    temp_output_path, fourcc, fps, (width, height)
    )

    if not writer.isOpened():
        cap.release()
        return "Could not create output video", 500

    counts = {}
    frames_processed = 0

    try:
        while True:
            success, frame = cap.read()

            if not success:
                break

            results = model.predict(
                frame, imgsz=416, conf=0.35,
                device="cpu", verbose=False
            )

            annotated = results[0].plot()

            for box in results[0].boxes:
                class_id = int(box.cls[0])
                label = model.names[class_id]
                counts[label] = counts.get(label, 0) + 1

            writer.write(annotated)
            frames_processed += 1

    finally:
        cap.release()
        writer.release()

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", temp_output_path,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            "-an", output_path
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE
    )

    os.remove(temp_output_path)

    return render_template(
        "result.html",
        video=output_name,
        counts=counts,
        frames=frames_processed,
        total=total_frames
    )


@app.route("/outputs/<filename>")
def output_video(filename):
    return send_from_directory(OUTPUT_DIR, filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
