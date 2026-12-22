from flask import Flask, render_template, request, send_from_directory

from app.video_processor import process_video
from app.utils import (
    BASE_DIR,
    VIDEO_DIR,
    OUTPUT_DIR,
    ALLOWED_EXTENSIONS,
    MAX_CONTENT_LENGTH,
    create_directories,
    get_file_extension,
    generate_video_names
)

import os


def create_app():
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, "templates"),
        static_folder=os.path.join(BASE_DIR, "static")
    )

    app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

    create_directories()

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

        extension = get_file_extension(file.filename)

        if extension not in ALLOWED_EXTENSIONS:
            return "Unsupported video format", 400

        input_name, output_name, temp_name = generate_video_names(extension)

        input_path = os.path.join(VIDEO_DIR, input_name)
        output_path = os.path.join(OUTPUT_DIR, output_name)
        temp_output_path = os.path.join(OUTPUT_DIR, temp_name)

        file.save(input_path)

        try:
            frames_processed, total_frames, counts = process_video(
                input_path,
                temp_output_path,
                output_path
            )

        except Exception:
            app.logger.exception("Video processing failed")
            return "Video processing failed. Please check the server logs.", 500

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

    return app