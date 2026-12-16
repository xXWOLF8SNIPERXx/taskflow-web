from flask import Flask, render_template, request, redirect, url_for
from task_service import add_task, count_tasks, remove_task

app = Flask(__name__)
tasks = []

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    if request.method == "POST":
        title = request.form.get("title", "")
        try:
            add_task(tasks, title)
            return redirect(url_for("index"))
        except ValueError as e:
            error = str(e)
    return render_template("index.html", tasks=tasks, total=count_tasks(tasks), error=error)

@app.route("/delete/<title>", methods=["POST"])
def delete(title):
    remove_task(tasks, title)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)