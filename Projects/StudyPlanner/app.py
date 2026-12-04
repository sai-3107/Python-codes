
from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import date

app = Flask(__name__)

DATA_FILE = "tasks.json"


# Load saved tasks
def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Save tasks
def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


# Display the home page
@app.route("/")
def home():
    tasks = load_tasks()

    total_tasks = len(tasks)
    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )
    pending_tasks = total_tasks - completed_tasks
    today = date.today().isoformat()

    overdue_tasks = sum(
        1 for task in tasks
        if not task["completed"]
        and task.get("deadline", "")
        and task["deadline"] < today
    )

    progress = (
        round(completed_tasks / total_tasks * 100)
        if total_tasks else 0
    )

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        overdue_tasks=overdue_tasks,
        progress=progress,
        today=today
    )


# Add a study task
@app.route("/add", methods=["POST"])
def add_task():
    subject = request.form.get("subject", "").strip()
    description = request.form.get("description", "").strip()
    study_date = request.form.get("study_date", "")
    deadline = request.form.get("deadline", "")

    # Check that all fields are filled in
    if not all([subject, description, study_date, deadline]):
        return redirect(url_for("home"))

    # Deadline cannot be before the study date
    if deadline < study_date:
        return redirect(url_for("home"))

    tasks = load_tasks()

    new_id = max(
        (task["id"] for task in tasks),
        default=0
    ) + 1

    new_task = {
        "id": new_id,
        "subject": subject,
        "description": description,
        "study_date": study_date,
        "deadline": deadline,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)

    return redirect(url_for("home"))


# Mark task completed or pending
@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break

    save_tasks(tasks)
    return redirect(url_for("home"))


# Delete a task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    tasks = load_tasks()

    tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    save_tasks(tasks)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
