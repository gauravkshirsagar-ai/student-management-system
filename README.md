# 🎓 Student Management System

A desktop-based **Student Management System** developed using **Python, Tkinter, and SQLite3**. This application provides a simple graphical interface to manage student records, including adding, searching, and deleting student information.

## 📌 Project Overview

The Student Management System is designed to make student record management simple and organized. It allows users to store student details in an SQLite database and retrieve or delete records through an interactive desktop application.

## ✨ Features

- **Add Student:** Add student details such as Student ID, Name, Grade, and Stream.
- **Search Student:** Search student records using Student ID and Stream.
- **Delete Student:** Delete selected student records with confirmation.
- **Duplicate ID Validation:** Prevents adding students with an existing Student ID.
- **SQLite Database:** Stores student records persistently.
- **Loading Animation:** Displays a loading animation during page transitions.
- **Keyboard Navigation:** Navigate through student records using Up and Down arrow keys.
- **User-Friendly GUI:** Simple desktop interface with organized screens.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Tkinter | Graphical User Interface |
| SQLite3 | Database management |
| Threading | Loading animation |
| ttk.Treeview | Displaying student records |

## 📂 Project Structure

```text
student-management-system/
│
├── main.py
├── students.db
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gauravkshirsagar-ai/student-management-system.git
```

### 2. Navigate to Project Folder

```bash
cd student-management-system
```

### 3. Run the Application

```bash
python main.py
```

**Note:** Python 3 is required. Tkinter is included with many standard Python installations. On some Linux systems, it may need to be installed separately.

The SQLite database is initialized automatically when the application starts.

## 🖥️ Application Modules

### 1. Main Menu
- Add Student
- Search Student
- Exit

### 2. Add Student Module

Users can enter:
- Student ID
- Student Name
- Grade
- Stream

The application validates empty fields and duplicate Student IDs before saving records.

### 3. Search Student Module

Users can search records using:
- Student ID
- Stream

Matching student records are displayed in a table.

### 4. Delete Student Module

Users can select a student record from the table and delete it after confirmation.

## 🗄️ Database Structure

The application uses an SQLite database named `students.db`.

**Table: students**

| Column | Description |
|---|---|
| id | Unique Student ID (Primary Key) |
| name | Student Name |
| grade | Student Grade |
| stream | Student Stream |

## 🎯 Project Objectives

- Develop a desktop-based student record management application.
- Understand Python GUI development using Tkinter.
- Implement database connectivity using SQLite3.
- Perform basic CRUD operations (Create, Read, Delete).
- Improve data validation and user interaction.

## 🚀 Future Improvements

- Update/Edit Student Details
- Advanced search and filtering
- Student attendance management
- Export student records to CSV or Excel
- Login and authentication system
- Improved database and error handling

## 👨‍💻 Author

**Gaurav Kshirsagar**

GitHub: [gauravkshirsagar-ai](https://github.com/gauravkshirsagar-ai)

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub.

---

**Developed with Python ❤️**
