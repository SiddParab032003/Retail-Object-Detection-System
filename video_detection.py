from ultralytics import YOLO
import cv2

# Load trained model
model = YOLO("yolov8n.pt")
#model = YOLO("runs/detect/train-4/weights/best.pt")

# Open video file
video_path = "shopping_video.mp4"

cap = cv2.VideoCapture(video_path)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Run detection
    results = model(frame)

    # Draw detections
    annotated_frame = results[0].plot()

    # Read detections
    for box in results[0].boxes:

        class_id = int(box.cls[0])

        class_name = model.names[class_id]

        # Optional rename
        if class_name == "retailed product detected":
            class_name = "oreo"

        print("Detected:", class_name)

    # Show video
    cv2.imshow(
        "Video Detection",
        annotated_frame
    )

    # Quit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release
cap.release()

cv2.destroyAllWindows()