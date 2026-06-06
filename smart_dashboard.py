from ultralytics import YOLO
import cv2
import tkinter as tk
from PIL import Image, ImageTk
from save_data import load_data

# -----------------------------
# Load Custom Model
# -----------------------------
#model = YOLO("runs/detect/train-4/weights/best.pt")
model = YOLO("yolov8n.pt")

# -----------------------------
# Webcam
# -----------------------------
cap = cv2.VideoCapture(0)

# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("Smart Shopping Assistant")

root.geometry("1200x700")

root.configure(bg="#1e1e1e")

# -----------------------------
# Left Frame
# -----------------------------
left_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

left_frame.pack(
    side="left",
    padx=20,
    pady=20
)

camera_label = tk.Label(
    left_frame
)

camera_label.pack()

# -----------------------------
# Right Frame
# -----------------------------
right_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

right_frame.pack(
    side="right",
    padx=20
)

# -----------------------------
# Title
# -----------------------------
title_label = tk.Label(

    right_frame,

    text="Shopping Dashboard",

    font=("Arial",22,"bold"),

    bg="#1e1e1e",

    fg="white"

)

title_label.pack(
    pady=20
)

# -----------------------------
# Pending
# -----------------------------
tk.Label(

    right_frame,

    text="Pending Items",

    font=("Arial",16,"bold"),

    bg="#1e1e1e",

    fg="orange"

).pack()

pending_listbox = tk.Listbox(

    right_frame,

    width=25,

    height=10,

    font=("Arial",14)

)

pending_listbox.pack(
    pady=10
)

# -----------------------------
# Picked
# -----------------------------
tk.Label(

    right_frame,

    text="Picked Items",

    font=("Arial",16,"bold"),

    bg="#1e1e1e",

    fg="lightgreen"

).pack()

picked_listbox = tk.Listbox(

    right_frame,

    width=25,

    height=10,

    font=("Arial",14)

)

picked_listbox.pack(
    pady=10
)

# -----------------------------
# Active Item
# -----------------------------
active_status_label = tk.Label(

    right_frame,

    text="Active Item: None",

    font=("Arial",16,"bold"),

    bg="#1e1e1e",

    fg="cyan"

)

active_status_label.pack(
    pady=20
)

# -----------------------------
# Dashboard Refresh
# -----------------------------
def update_lists():

    data = load_data()

    pending_listbox.delete(
        0,
        tk.END
    )

    picked_listbox.delete(
        0,
        tk.END
    )

    # Pending
    for item in data["pending"]:

        pending_listbox.insert(
            tk.END,
            item
        )

    # Picked
    for item in data["picked"]:

        picked_listbox.insert(
            tk.END,
            item
        )

    # Active Item
    if data["active"]:

        active_status_label.config(

            text=f"Active Item: {data['active']}"

        )

    else:

        active_status_label.config(

            text="Active Item: None"

        )

    root.after(
        500,
        update_lists
    )

# -----------------------------
# Camera Update
# -----------------------------
def update_camera():

    ret, frame = cap.read()

    if ret:

        results = model(frame)

        annotated = results[0].plot()

        rgb = cv2.cvtColor(

            annotated,

            cv2.COLOR_BGR2RGB

        )

        img = Image.fromarray(
            rgb
        )

        imgtk = ImageTk.PhotoImage(
            image=img
        )

        camera_label.imgtk = imgtk

        camera_label.configure(
            image=imgtk
        )

    camera_label.after(
        10,
        update_camera
    )

# -----------------------------
# Start
# -----------------------------
update_lists()

update_camera()

root.mainloop()

cap.release()

cv2.destroyAllWindows()