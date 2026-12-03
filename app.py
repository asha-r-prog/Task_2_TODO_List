from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
from datetime import datetime
import json
import uuid

app = Flask(__name__)
app.secret_key = "change-this-secret-key-for-production"

DATA_FILE = Path(__file__).with_name("tasks.json")
MAX_TITLE_LENGTH = 120
MAX_DESCRIPTION_LENGTH = 300


def load_tasks():
    """Load tasks from JSON. Return an empty list if the file is missing or invalid."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    """Save tasks safely to the JSON data file."""
    temporary_file = DATA_FILE.with_suffix(".tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)
    temporary_file.replace(DATA_FILE)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        # Server-side validation (JavaScript validation is also provided).
        if not title:
            flash("Please enter a task before adding it.", "error")
        elif len(title) > MAX_TITLE_LENGTH:
            flash(f"Task name must be {MAX_TITLE_LENGTH} characters or fewer.", "error")
        elif len(description) > MAX_DESCRIPTION_LENGTH:
            flash(f"Description must be {MAX_DESCRIPTION_LENGTH} characters or fewer.", "error")
        else:
            tasks = load_tasks()
            tasks.insert(0, {
                "id": str(uuid.uuid4()),
                "title": title,
                "description": description,
                "completed": False,
                "created_at": datetime.now().strftime("%d %b %Y, %I:%M %p")
            })
            save_tasks(tasks)
            flash("Task added successfully!", "success")
        return redirect(url_for("index"))

    tasks = load_tasks()
    total = len(tasks)
    completed = sum(1 for task in tasks if task.get("completed", False))
    pending = total - completed
    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending
    )


@app.post("/toggle/<task_id>")
def toggle_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task.get("id") == task_id:
            task["completed"] = not task.get("completed", False)
            save_tasks(tasks)
            flash("Task status updated.", "success")
            break
    else:
        flash("Task not found.", "error")
    return redirect(url_for("index"))


@app.post("/delete/<task_id>")
def delete_task(task_id):
    tasks = load_tasks()
    updated_tasks = [task for task in tasks if task.get("id") != task_id]
    if len(updated_tasks) == len(tasks):
        flash("Task not found.", "error")
    else:
        save_tasks(updated_tasks)
        flash("Task deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
