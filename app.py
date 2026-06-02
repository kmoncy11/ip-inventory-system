
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
DB = "devices.db"

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS devices(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_name TEXT,
        category TEXT,
        ip_address TEXT,
        mac_address TEXT,
        department TEXT,
        location TEXT,
        vendor TEXT,
        serial_number TEXT,
        remarks TEXT
    )
    ''')
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM devices ORDER BY id DESC")
    devices = cur.fetchall()
    conn.close()
    return render_template("index.html", devices=devices)

@app.route("/add", methods=["POST"])
def add():
    data = (
        request.form["device_name"],
        request.form["category"],
        request.form["ip_address"],
        request.form["mac_address"],
        request.form["department"],
        request.form["location"],
        request.form["vendor"],
        request.form["serial_number"],
        request.form["remarks"]
    )

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
    INSERT INTO devices
    (device_name, category, ip_address, mac_address,
    department, location, vendor, serial_number, remarks)
    VALUES (?,?,?,?,?,?,?,?,?)
    ''', data)

    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("DELETE FROM devices WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
