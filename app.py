import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Тапсырмалар жедел жадта сақталады (сервер қайта іске қосылса, өшеді)
tasks = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            tasks.append({"title": title, "done": False})
        return redirect(url_for("home"))
    return render_template("index.html", tasks=tasks)


@app.route("/done/<int:task_id>")
def done(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = True
    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>")
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("home"))


# Қосымша тапсырма: қате URL үшін 404 беті
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # Жергілікті іске қосу. Бұлтта gunicorn қолданылады, бұл блок орындалмайды,
    # сондықтан debug режимі жария ортада қосылмайды.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
