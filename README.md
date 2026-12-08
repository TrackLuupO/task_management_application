# Task Management Application [by LCU]

## Description
A simple, web-based Task Management Application built with Python Flask, SQLite, HTML, CSS (Bootstrap), and JavaScript. It allows users to manage daily tasks efficiently.

## Features
- Create tasks with title and description.
- View all saved tasks.
- Edit existing tasks.
- Delete tasks (with JS confirmation prompt).
- Toggle task status between Pending and Completed.
- Filter tasks by status (All, Pending, Completed).
- Persistent data storage using SQLite.

## Setup and Installation
1. Clone the repository / extract the files.
2. Open the terminal in the project directory.
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux).
5. Install dependencies: `pip install flask`
6. Initialize the database: `python init_db.py`
7. Run the application: `python app.py`
8. Open your browser and navigate to `http://127.0.0.1:5000`

## Technical Stack
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **Database:** SQLite3
