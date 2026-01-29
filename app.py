from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import sqlite3, os

app = Flask(__name__)
CORS(app)

# ---------- CONFIG ----------
DATA_PATH = "."
DATABASE = "database.db"
UPLOAD_FOLDER = "uploads"
FRONTEND_FOLDER = "frontend"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ---------- DATABASE ----------
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS projects(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        description TEXT,
        image TEXT
    )""")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS clients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        description TEXT,
        designation TEXT,
        image TEXT
    )""")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS contacts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT,
        email TEXT,
        mobile TEXT,
        city TEXT
    )""")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS subscribers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE
    )""")

    conn.commit()
    conn.close()


# ---------- FRONTEND ROUTES ----------
@app.route("/")
def serve_frontend():
    # Landing Page
    return send_from_directory(FRONTEND_FOLDER, "index.html")


@app.route("/admin")
def serve_admin():
    # Admin Panel
    return send_from_directory(FRONTEND_FOLDER, "admin.html")


@app.route("/<path:path>")
def serve_static(path):
    # For CSS, JS, images, etc.
    return send_from_directory(FRONTEND_FOLDER, path)


# ---------- IMAGE ACCESS ----------
@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


# ---------- PROJECTS ----------
@app.route("/api/projects", methods=["GET", "POST"])
def projects():
    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        image = request.files["image"]

        filename = secure_filename(image.filename)
        image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO projects (name, description, image) VALUES (?, ?, ?)",
            (name, description, filename)
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Project added"}), 201

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT name, description, image FROM projects")
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify(data)


# ---------- CLIENTS ----------
@app.route("/api/clients", methods=["GET", "POST"])
def clients():
    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        designation = request.form["designation"]
        image = request.files["image"]

        filename = secure_filename(image.filename)
        image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO clients (name, description, designation, image) VALUES (?, ?, ?, ?)",
            (name, description, designation, filename)
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Client added"}), 201

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT name, description, designation, image FROM clients")
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify(data)


# ---------- CONTACT FORM ----------
@app.route("/api/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        data = request.json

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO contacts (full_name, email, mobile, city)
            VALUES (?, ?, ?, ?)
        """, (
            data["full_name"],
            data["email"],
            data["mobile"],
            data["city"]
        ))
        conn.commit()
        conn.close()
        return jsonify({"message": "Contact saved"}), 201

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT full_name, email, mobile, city FROM contacts")
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify(data)


# ---------- NEWSLETTER ----------
@app.route("/api/subscribe", methods=["GET", "POST"])
def subscribe():
    if request.method == "POST":
        email = request.json["email"]

        conn = get_db()
        cur = conn.cursor()
        try:
            cur.execute("INSERT INTO subscribers (email) VALUES (?)", (email,))
            conn.commit()
        except:
            conn.close()
            return jsonify({"message": "Already subscribed"}), 409

        conn.close()
        return jsonify({"message": "Subscribed"}), 201

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT email FROM subscribers")
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify(data)


# ---------- ADMIN STATS ----------
@app.route("/api/admin/stats")
def admin_stats():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM projects")
    projects = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM clients")
    clients = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM contacts")
    contacts = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM subscribers")
    subscribers = cur.fetchone()[0]

    conn.close()

    return jsonify({
        "projects": projects,
        "clients": clients,
        "contacts": contacts,
        "subscribers": subscribers
    })


# ---------- START ----------
init_db()

if __name__ == "__main__":
    app.run()
