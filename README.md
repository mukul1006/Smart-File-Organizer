# Smart File Organizer

![Application Preview](screenshots/main-ui.png)

A **modern Python desktop tool** that automatically organizes files into categorized folders.
This project helps users clean messy directories by sorting files based on their **type, extension, and category**.

It provides a simple interface where users can select a folder and organize all files in seconds.

---

## Features

* Clean and simple graphical interface
* Automatically organize files into categorized folders
* Supports multiple file types
* Select folder using a **Browse Folder** button
* Organizes large directories instantly
* Reduces manual file management
* Lightweight and easy to use

---

## Supported File Categories

The organizer automatically groups files into folders such as:

* Images (`.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp`)
* Videos (`.mp4`, `.mkv`, `.avi`, `.mov`)
* Audio (`.mp3`, `.wav`, `.aac`)
* Documents (`.pdf`, `.docx`, `.txt`)
* Archives (`.zip`, `.rar`)
* Other files

If a category folder does not exist, the program automatically creates it.

---

## Application Screenshots

### Main Interface

![Main UI](screenshots/main-ui.png)

### Select Folder

![Browse Folder](screenshots/browse-folder.png)

### Before Organizing Files

![Before Organize](screenshots/before-organize.png)

### File Organization Process

![Organization Process](screenshots/organization-of-files.png)

### After Organizing Files

![After Organize](screenshots/after-organize.png)

---

## Technologies Used

* Python
* Tkinter (GUI)
* OS module (file management)
* Shutil module (moving files)

---

## Installation

### 1. Clone the repository

```
git clone https://github.com/mukul1006/Smart-File-Organizer.git
cd SmartFileOrganizer
```

### 2. Install Python

Make sure Python is installed on your system.

Check using:

```
python --version
```

---

## Running the Application

Run the program using:

```
python main.py
```

---

## How to Use

1. Launch the application.
2. Click the **Browse Folder** button.
3. Select the folder you want to organize.
4. The application will automatically sort files into categorized folders.
5. Organized folders will appear inside the selected directory.

---

## Project Structure

```
Smart-File-Organizer
│
├── main.py
├── README.md
│
└── screenshots
    ├── main-ui.png
    ├── browse-folder.png
    ├── before-organize.png
    ├── organization-of-files.png
    └── after-organize.png
```

---

## Future Improvements

* Drag & drop folder support
* More advanced file categorization
* File preview system
* Desktop installer (.exe)
* Dark mode interface

---

## Author

**Mukul Kumar**

This project was created as a **portfolio project to demonstrate Python automation and GUI development skills.**

---

## License

This project is open-source and available for learning and educational purposes.
