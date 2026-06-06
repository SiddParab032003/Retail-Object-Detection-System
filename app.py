import tkinter as tk

# Store shopping items
shopping_list = []

# Function to add item
def add_item():

    item = item_entry.get().lower()

    if item != "":

        shopping_list.append(item)

        listbox.insert(tk.END, item)

        item_entry.delete(0, tk.END)

# Main window
root = tk.Tk()

root.title("Smart Assistant")

root.geometry("400x500")

# Heading
title_label = tk.Label(
    root,
    text="Smart Assistant",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=10)

# Entry box
item_entry = tk.Entry(root, width=30, font=("Arial", 14))

item_entry.pack(pady=10)

# Add button
add_button = tk.Button(
    root,
    text="Add Item",
    font=("Arial", 12),
    command=add_item
)

add_button.pack(pady=5)

# Shopping list display
listbox = tk.Listbox(
    root,
    width=30,
    height=15,
    font=("Arial", 12)
)

listbox.pack(pady=20)

# Run app
root.mainloop()