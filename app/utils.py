import os
import uuid

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VIDEO_DIR = os.path.join(BASE_DIR, "videos")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

ALLOWED_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv"}

MAX_CONTENT_LENGTH = 200 * 1024 * 1024


def create_directories():
    os.makedirs(VIDEO_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def get_file_extension(filename):
    return os.path.splitext(filename)[1].lower()


def generate_video_names(extension):
    video_id = uuid.uuid4().hex[:8]

    input_name = video_id + extension
    output_name = video_id + "_processed.mp4"
    temp_name = video_id + "_temp.mp4"

    return input_name, output_name, temp_name