from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------- DATABASE INIT ----------
def init_db():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS coffees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        votes INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM coffees")

    if cur.fetchone()[0] == 0:
        coffees = [
            ("Ethiopian Yirgacheffe", 121),
            ("Sumatra Mandheling", 150),
            ("Cold Brew Nitro", 120),
            ("Vanilla Latte", 125),
            ("Mexican Chiapas", 120)
        ]

        cur.executemany(
            "INSERT INTO coffees(name, votes) VALUES(?, ?)",
            coffees
        )

    conn.commit()
    conn.close()


# ---------- ROUTES ----------
@app.route("/")
def home():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM coffees
        ORDER BY votes DESC
    """)

    coffees = cur.fetchall()

    conn.close()

    return render_template("index.html", coffees=coffees)


@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

# ---------- START APP ----------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)