import tkinter as tk

# -----------------------------
# Sample Data
# -----------------------------
import shopping_data
# -----------------------------
# Functions
# -----------------------------
def add_item():

    item = item_entry.get().lower()

    if item != "":

        shopping_data.pending_items.append(item)

        update_lists()

        item_entry.delete(0, tk.END)

def remove_item():

    selected = pending_listbox.curselection()

    if selected:

        item = pending_listbox.get(selected)

        shopping_data.pending_items.remove(item)

        update_lists()

def update_lists():

    pending_listbox.delete(0, tk.END)

    picked_listbox.delete(0, tk.END)

    for item in shopping_data.pending_items:

        pending_listbox.insert(tk.END, item)

    for item in shopping_data.picked_items:

        picked_listbox.insert(tk.END, item)

# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("Smart Shopping Assistant")

root.geometry("800x500")

root.configure(bg="#1e1e1e")

# -----------------------------
# Title
# -----------------------------
title_label = tk.Label(
    root,
    text="Smart Shopping Assistant",
    font=("Arial", 22, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title_label.pack(pady=10)

# -----------------------------
# Top Frame
# -----------------------------
top_frame = tk.Frame(root, bg="#1e1e1e")

top_frame.pack(pady=10)

# Entry Box
item_entry = tk.Entry(
    top_frame,
    font=("Arial", 14),
    width=25
)

item_entry.grid(row=0, column=0, padx=10)

# Add Button
add_button = tk.Button(
    top_frame,
    text="Add Item",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    command=add_item
)

add_button.grid(row=0, column=1, padx=5)

# Remove Button
remove_button = tk.Button(
    top_frame,
    text="Remove Item",
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
    command=remove_item
)

remove_button.grid(row=0, column=2, padx=5)

# -----------------------------
# Main Content Frame
# -----------------------------
content_frame = tk.Frame(root, bg="#1e1e1e")

content_frame.pack(pady=20)

# -----------------------------
# Pending Items
# -----------------------------
pending_label = tk.Label(
    content_frame,
    text="Pending Items",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="orange"
)

pending_label.grid(row=0, column=0, pady=10)

pending_listbox = tk.Listbox(
    content_frame,
    width=25,
    height=12,
    font=("Arial", 13)
)

pending_listbox.grid(row=1, column=0, padx=20)

# -----------------------------
# Picked Items
# -----------------------------
picked_label = tk.Label(
    content_frame,
    text="Picked Items",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="lightgreen"
)

picked_label.grid(row=0, column=1, pady=10)

picked_listbox = tk.Listbox(
    content_frame,
    width=25,
    height=12,
    font=("Arial", 13)
)

picked_listbox.grid(row=1, column=1, padx=20)

# -----------------------------
# Active Item Display
# -----------------------------
active_label = tk.Label(
    root,
    text=f"Active Item: {shopping_data.active_item}",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

active_label.pack(pady=10)

# -----------------------------
# Initialize Lists
# -----------------------------
update_lists()

# -----------------------------
# Run App
# -----------------------------
root.mainloop()