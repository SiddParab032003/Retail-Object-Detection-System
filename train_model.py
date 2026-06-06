from ultralytics import YOLO

# Load base YOLO model
model = YOLO("yolov8n.pt")

# Train custom dataset
model.train(
    data="Retail Product Detection.v1i.yolov8/data.yaml",
    epochs=50,
    imgsz=640
)