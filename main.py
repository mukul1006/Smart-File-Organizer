import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext

# File types
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Music": [".mp3", ".wav"],
    "Programs": [".exe", ".msi"],
}

# Browse folder
def browse_folder():
    folder = filedialog.askdirectory()
    folder_path.set(folder)

# Organize files
def organize_files():
    folder = folder_path.get()

    if not folder:
        log.insert(tk.END, "⚠ Please select a folder\n")
        return

    files = os.listdir(folder)
    total_files = len(files)

    progress["maximum"] = total_files
    file_counter.config(text=f"Files Found: {total_files}")

    count = 0

    for file in files:

        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):

            extension = Path(file).suffix.lower()
            moved = False

            for category, extensions in file_types.items():

                if extension in extensions:

                    new_folder = os.path.join(folder, category)
                    os.makedirs(new_folder, exist_ok=True)

                    shutil.move(file_path, os.path.join(new_folder, file))

                    log.insert(tk.END, f"Moved {file} → {category}\n")

                    moved = True
                    break

            if not moved:
                other = os.path.join(folder, "Others")
                os.makedirs(other, exist_ok=True)

                shutil.move(file_path, os.path.join(other, file))
                log.insert(tk.END, f"Moved {file} → Others\n")

        count += 1
        progress["value"] = count
        root.update_idletasks()

    log.insert(tk.END, "\n✅ Organization Complete!\n")


# GUI Window
root = tk.Tk()
root.title("Smart File Organizer")
root.geometry("700x500")
root.resizable(False, False)

folder_path = tk.StringVar()

# Title
title = tk.Label(root, text="Smart File Organizer", font=("Arial", 20, "bold"))
title.pack(pady=10)

# Folder frame
frame = tk.Frame(root)
frame.pack(pady=10)

entry = tk.Entry(frame, textvariable=folder_path, width=50)
entry.pack(side=tk.LEFT, padx=5)

browse_btn = tk.Button(frame, text="Browse", command=browse_folder)
browse_btn.pack(side=tk.LEFT)

# Organize button
organize_btn = tk.Button(root, text="Organize Files", font=("Arial", 12, "bold"), command=organize_files)
organize_btn.pack(pady=10)

# File counter
file_counter = tk.Label(root, text="Files Found: 0", font=("Arial", 11))
file_counter.pack()

# Progress bar
progress = ttk.Progressbar(root, length=500)
progress.pack(pady=10)

# Log window
log = scrolledtext.ScrolledText(root, width=80, height=15)
log.pack(pady=10)

root.mainloop()