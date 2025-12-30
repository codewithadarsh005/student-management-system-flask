from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        city = request.form["city"]

        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO students (name, age, city) VALUES (%s,%s,%s)",
            (name, age, city)
        )
        conn.commit()
        conn.close()
        return redirect("/view")

    return render_template("add.html")

@app.route("/view")
def view_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    conn.close()
    return render_template("view.html", students=data)

if __name__ == "__main__":
    app.run()
