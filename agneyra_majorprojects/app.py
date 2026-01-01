from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"


# ---------- DATABASE CONNECTION ----------
def get_db():
    return sqlite3.connect("users.db")


# ---------- LOGIN ----------
@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT id FROM users WHERE email=? AND password=?",
            (email, password),
        )
        user = cur.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            return redirect(url_for("dashboard"))
        else:
            return "Invalid Login"

    return render_template("login.html")


# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT title, amount, category FROM expenses WHERE user_id=?",
        (session["user_id"],),
    )
    expenses = cur.fetchall()
    conn.close()

    return render_template("dashboard.html", expenses=expenses)


# ---------- ADD EXPENSE ----------
@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO expenses (title, amount, category, user_id) VALUES (?, ?, ?, ?)",
            (title, amount, category, session["user_id"]),
        )
        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    return render_template("add_expense.html")


# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)