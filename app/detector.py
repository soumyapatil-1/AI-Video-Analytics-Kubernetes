from ultralytics import YOLO

# Load YOLOv8 model
model = YOLO("yolov8n.pt")


def detect_objects(frame):
    results = model.predict(
        frame,
        imgsz=416,
        conf=0.35,
        device="cpu",
        verbose=False
    )

    annotated_frame = results[0].plot()

    counts = {}

    for box in results[0].boxes:
        class_id = int(box.cls[0])
        label = model.names[class_id]
        counts[label] = counts.get(label, 0) + 1

    return annotated_frame, counts