# Daylist – To-Do List Application

A responsive task manager built with Python, Flask, HTML, CSS and JavaScript.

## Features
- Add tasks with optional descriptions
- View all tasks
- Mark tasks as completed or pending
- Delete tasks with a confirmation prompt
- Filter All, Pending and Completed tasks
- Dashboard counts for total, pending and completed tasks
- Automatic JSON file storage
- Client-side and server-side input validation
- Responsive layout for desktop, tablet and mobile

## Requirements
- Python 3.9 or newer
- pip

## Run locally

1. Extract the project ZIP.
2. Open a terminal in the `todo_list_application` folder.
3. (Recommended) Create and activate a virtual environment:

   Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS / Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open this address in your browser:

   http://127.0.0.1:5000

## Data storage
Tasks are saved automatically in `tasks.json` in the project folder. The file is created when the first task is added.

## Project structure

```text
todo_list_application/
├── app.py
├── requirements.txt
├── README.md
├── tasks.json          # created automatically
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Notes
- Flask's built-in development server is intended for local development, not production hosting.
- Before deploying publicly, set a strong secret key using an environment variable and turn off debug mode.
