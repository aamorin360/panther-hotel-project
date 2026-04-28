from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "hotel.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            checkin TEXT NOT NULL,
            checkout TEXT NOT NULL,
            room_type TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/reservation", methods=["GET", "POST"])
def reservation():
    if request.method == "POST":
        name = request.form["name"]
        checkin = request.form["checkin"]
        checkout = request.form["checkout"]
        room_type = request.form["room_type"]

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO reservations (name, checkin, checkout, room_type)
            VALUES (?, ?, ?, ?)
        """, (name, checkin, checkout, room_type))
        conn.commit()
        conn.close()

        return render_template(
            "confirmation.html",
            name=name,
            checkin=checkin,
            checkout=checkout,
            room_type=room_type
        )

    return render_template("reservation.html")


@app.route("/manager")
def manager():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations ORDER BY id DESC")
    reservations = cursor.fetchall()
    conn.close()
    return render_template("manager.html", reservations=reservations)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)