from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# ---------------- DB CONNECTION ----------------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sreedevi0#",
        database="pg_management"
    )

# ---------------- CREATE TABLE (RUN ONCE) ----------------
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            adm_no VARCHAR(20) PRIMARY KEY,
            name VARCHAR(100),
            room VARCHAR(10),
            contact VARCHAR(15),
            join_year INT,
            caution_deposit INT
        )
    ''')
    conn.commit()
    cursor.close()
    conn.close()

init_db()

# ---------------- ADD STUDENT ----------------
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students VALUES (%s,%s,%s,%s,%s,%s)",
        (
            data['adm_no'],
            data['name'],
            data['room'],
            data['contact'],
            data['join_year'],
            data['caution_deposit']
        )
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Student added successfully"})

# ---------------- GET ALL STUDENTS ----------------
@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(students)
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INT AUTO_INCREMENT PRIMARY KEY,
            complaint_id VARCHAR(50),
            room_no VARCHAR(20),
            issue TEXT,
            payment VARCHAR(50)
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------- ADD COMPLAINT ----------
@app.route("/add-complaint", methods=["POST"])
def add_complaint():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO complaints (complaint_id, room_no, issue, payment) VALUES (%s,%s,%s,%s)",
        (data["complaint_id"], data["room_no"], data["issue"], data["payment"])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Complaint added"})

# ---------- GET COMPLAINTS ----------
@app.route("/complaints", methods=["GET"])
def get_complaints():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM complaints")
    data = cursor.fetchall()
    conn.close()
    return jsonify(data)

# ---------- DELETE COMPLAINT (RESOLVED) ----------
@app.route("/resolve-complaint/<int:id>", methods=["DELETE"])
def resolve_complaint(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM complaints WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Complaint resolved"})
def init_fee_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fees (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_id VARCHAR(50),
            name VARCHAR(100),
            room_no VARCHAR(20),
            month VARCHAR(20),
            amount VARCHAR(20)
        )
    """)
    conn.commit()
    conn.close()

init_fee_table()
@app.route("/add-fee", methods=["POST"])
def add_fee():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO fees (student_id, name, room_no, month, amount)
        VALUES (%s,%s,%s,%s,%s)
    """, (
        data["student_id"],
        data["name"],
        data["room_no"],
        data["month"],
        data["amount"]
    ))
    conn.commit()
    conn.close()
    return jsonify({"message": "Fee added"})
@app.route("/pending-fees/<month>", methods=["GET"])
def pending_fees(month):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.adm_no, s.name, s.room
        FROM students s
        WHERE s.adm_no NOT IN (
            SELECT student_id FROM fees WHERE month=%s
        )
    """, (month,))

    data = cursor.fetchall()
    conn.close()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
