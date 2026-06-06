from ultralytics import YOLO
import cv2
from plyer import notification
import time
import shopping_data
from save_data import save_data

# Load Custom YOLO Model
model = YOLO("yolov8n.pt")
#model = YOLO("runs/detect/train-4/weights/best.pt")


# Cart Zone Coordinates

cart_x1 = 400
cart_y1 = 250

cart_x2 = 620
cart_y2 = 470

# Track object time inside cart
cart_entry_times = {}

# Open Webcam
cap = cv2.VideoCapture(0)
# Create initial state file

save_data()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Run YOLO Tracking
    results = model.track(frame, persist=True)

    # Draw detections
    annotated_frame = results[0].plot()

    detected_objects = []

    # Track if cart should appear
    cart_zone_visible = False

    # Loop through detections
    for box in results[0].boxes:

        # Class ID
        class_id = int(box.cls[0])

        # Class Name
        class_name = model.names[class_id].lower()

        # OPTIONAL LABEL FIX
        if class_name == "retailed product detected":
            class_name = "oreo"

        # Tracking ID
        if box.id is not None:

            track_id = int(box.id[0])

        else:

            track_id = -1

        detected_objects.append(class_name)

        print(f"Tracking -> {class_name}, ID: {track_id}")

        # -----------------------------
        # Reminder Logic
        # -----------------------------
        if (
            class_name in shopping_data.pending_items
            and shopping_data.active_item is None
        ):

            shopping_data.active_item = class_name

            notification.notify(
                title="Reminder",
                message=f"{class_name} is in your shopping list!",
                timeout=3
            )

            print(f"🔔 {class_name} is in your shopping list!")

        # -----------------------------
        # Pickup Logic
        # -----------------------------
        if shopping_data.active_item == class_name:

            cart_zone_visible = True

            # Bounding Box
            x1, y1, x2, y2 = box.xyxy[0]

            x1, y1, x2, y2 = (
                int(x1),
                int(y1),
                int(x2),
                int(y2)
            )

            # Object Center
            object_center_x = (x1 + x2) // 2
            object_center_y = (y1 + y2) // 2

            # Check if inside cart zone
            inside_cart = (
                cart_x1 < object_center_x < cart_x2
                and
                cart_y1 < object_center_y < cart_y2
            )

            # -----------------------------
            # Object Entered Cart
            # -----------------------------
            if inside_cart:

                # Start timer
                if track_id not in cart_entry_times:

                    cart_entry_times[track_id] = time.time()

                # Time inside cart
                time_inside = (
                    time.time()
                    - cart_entry_times[track_id]
                )

                print(
                    f"{class_name} inside cart "
                    f"for {time_inside:.2f} sec"
                )

                # Confirm after 1.5 sec
                if time_inside > 1.5:

                    message = f"{class_name} added to cart!"

                    print(f"🛒 {message}")

                    notification.notify(
                        title="Item Picked",
                        message=message,
                        timeout=5
                    )

                    # Move item
                    shopping_data.picked_items.append(class_name)

                    shopping_data.pending_items.remove(class_name)

                    save_data()

                    print(
                        f"✅ Picked: "
                        f"{shopping_data.picked_items}"
                    )

                    print(
                        f"📌 Remaining: "
                        f"{shopping_data.pending_items}"
                    )

                    # Reset active item
                    shopping_data.active_item = None

                    # Remove timer
                    del cart_entry_times[track_id]

            # -----------------------------
            # Object Left Cart
            # -----------------------------
            else:

                if track_id in cart_entry_times:

                    del cart_entry_times[track_id]

    # Remove duplicates
    detected_objects = list(set(detected_objects))

    print("Detected:", detected_objects)

    # -----------------------------
    # Draw Cart Zone
    # -----------------------------
    if (
        cart_zone_visible
        and
        shopping_data.active_item is not None
    ):

        cv2.rectangle(
            annotated_frame,
            (cart_x1, cart_y1),
            (cart_x2, cart_y2),
            (0, 255, 0),
            3
        )

        cv2.putText(
            annotated_frame,
            f"DROP {shopping_data.active_item.upper()} HERE",
            (cart_x1, cart_y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    # Show Webcam
    cv2.imshow(
        "Smart Shopping Assistant",
        annotated_frame
    )

    # Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release
cap.release()

cv2.destroyAllWindows()