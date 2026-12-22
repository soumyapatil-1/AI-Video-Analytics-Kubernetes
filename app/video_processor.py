import cv2
import os
import subprocess

from app.detector import detect_objects


def process_video(input_path, temp_output_path, output_path):

    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        raise ValueError("Could not open video")

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps <= 0 or width <= 0 or height <= 0:
        cap.release()
        raise ValueError("Invalid video properties")

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        temp_output_path,
        fourcc,
        fps,
        (width, height)
    )

    if not writer.isOpened():
        cap.release()
        raise RuntimeError("Could not create output video")

    counts = {}
    frames_processed = 0

    try:
        while True:
            success, frame = cap.read()

            if not success:
                break

            annotated, frame_counts = detect_objects(frame)

            for label, count in frame_counts.items():
                counts[label] = counts.get(label, 0) + count

            writer.write(annotated)
            frames_processed += 1

    finally:
        cap.release()
        writer.release()

    try:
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
    finally:
        if os.path.exists(temp_output_path):
            os.remove(temp_output_path)

    return frames_processed, total_frames, counts