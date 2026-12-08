
import os
import csv
import io
from importlib import import_module
from datetime import date
from typing import Any

import os
import mysql.connector

try:
    load_dotenv = import_module("dotenv").load_dotenv
except ModuleNotFoundError:
    def load_dotenv(dotenv_path, override=False):
        try:
            with open(dotenv_path, encoding="utf-8") as env_file:
                for line in env_file:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    key, value = line.split("=", 1)
                    key = key.removeprefix("export ").strip()
                    value = value.strip().strip("\"'")
                    if override or key not in os.environ:
                        os.environ[key] = value
        except OSError:
            return False
        return True

# Load .env from the same folder as app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_FILE, override=True)

# MySQL configuration
DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", "gsmroot"),
    "database": os.getenv("MYSQL_DB", "student_ims"),
    "port": int(os.getenv("MYSQL_PORT", "3306"))
}

import mysql.connector
from mysql.connector import Error
from flask import Flask, render_template, request, redirect, url_for, flash, make_response

# Load .env from the same folder as app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")
load_dotenv(ENV_FILE, override=True)

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-secret-key")

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
    "database": os.getenv("MYSQL_DB", "student_ims"),
    "port": int(os.getenv("MYSQL_PORT", "3306"))
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def query(sql, values=(), one=False) -> Any:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(sql, values)
        return cursor.fetchone() if one else cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def execute(sql, values=()):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(sql, values)
        conn.commit()
        return cursor.lastrowid
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def grade_for(score):
    score = float(score)
    if score >= 90: return "A+"
    if score >= 80: return "A"
    if score >= 70: return "B+"
    if score >= 60: return "B"
    if score >= 50: return "C"
    if score >= 40: return "D"
    return "F"


@app.route("/")
def dashboard():
    stats = {
        "students": query(
            "SELECT COUNT(*) AS n FROM students", one=True)["n"],
        "courses": query(
            "SELECT COUNT(*) AS n FROM courses", one=True)["n"],
        "marks": query(
            "SELECT COUNT(*) AS n FROM marks", one=True)["n"],
        "average": query(
            "SELECT COALESCE(ROUND(AVG(score),1),0) AS n FROM marks",
            one=True)["n"]
    }

    recent = query("""
        SELECT s.student_id, s.full_name, s.email, s.department,
               COUNT(m.mark_id) AS assessments,
               COALESCE(ROUND(AVG(m.score),1),0) AS average_score
        FROM students s
        LEFT JOIN marks m ON m.student_id=s.student_id
        GROUP BY s.student_id, s.full_name, s.email, s.department
        ORDER BY s.created_at DESC LIMIT 6
    """)

    return render_template("index.html", stats=stats, recent=recent)


@app.route("/students", methods=["GET", "POST"])
def students():
    if request.method == "POST":
        data = (
            request.form["roll_no"].strip(),
            request.form["full_name"].strip(),
            request.form.get("email", "").strip() or None,
            request.form.get("phone", "").strip() or None,
            request.form.get("department", "").strip() or None,
            request.form.get("year", "").strip() or None
        )

        try:
            execute("""
                INSERT INTO students
                (roll_no, full_name, email, phone, department, study_year)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, data)
            flash("Student added successfully.", "success")
        except Error:
            app.logger.exception("Student insertion failed")
            flash("Could not add student. Check duplicate roll number/email.", "error")

        return redirect(url_for("students"))

    term = request.args.get("q", "").strip()

    if term:
        like = f"%{term}%"
        rows = query("""
            SELECT * FROM students
            WHERE roll_no LIKE %s OR full_name LIKE %s
            OR email LIKE %s OR department LIKE %s
            ORDER BY created_at DESC
        """, (like, like, like, like))
    else:
        rows = query("SELECT * FROM students ORDER BY created_at DESC")

    return render_template("students.html", students=rows, q=term)


@app.post("/students/<int:sid>/delete")
def delete_student(sid):
    execute("DELETE FROM students WHERE student_id=%s", (sid,))
    flash("Student deleted.", "success")
    return redirect(url_for("students"))


@app.route("/courses", methods=["GET", "POST"])
def courses():
    if request.method == "POST":
        try:
            execute("""
                INSERT INTO courses
                (course_code, course_name, credits, semester)
                VALUES (%s,%s,%s,%s)
            """, (
                request.form["course_code"].strip().upper(),
                request.form["course_name"].strip(),
                int(request.form.get("credits", 3)),
                request.form.get("semester", "").strip() or None
            ))
            flash("Course added successfully.", "success")
        except (Error, ValueError):
            app.logger.exception("Course insertion failed")
            flash("Could not add course.", "error")

        return redirect(url_for("courses"))

    rows = query("SELECT * FROM courses ORDER BY course_code")
    return render_template("courses.html", courses=rows)


@app.post("/courses/<int:cid>/delete")
def delete_course(cid):
    execute("DELETE FROM courses WHERE course_id=%s", (cid,))
    flash("Course deleted.", "success")
    return redirect(url_for("courses"))


@app.route("/marks", methods=["GET", "POST"])
def marks():
    if request.method == "POST":
        try:
            score = float(request.form["score"])

            if not 0 <= score <= 100:
                raise ValueError("Invalid score")

            execute("""
                INSERT INTO marks
                (student_id, course_id, assessment, score, max_score, exam_date)
                VALUES (%s,%s,%s,%s,100,%s)
                ON DUPLICATE KEY UPDATE
                score=VALUES(score), exam_date=VALUES(exam_date)
            """, (
                int(request.form["student_id"]),
                int(request.form["course_id"]),
                request.form["assessment"].strip(),
                score,
                request.form.get("exam_date") or date.today().isoformat()
            ))

            flash("Marks saved successfully.", "success")

        except (Error, ValueError):
            app.logger.exception("Marks insertion failed")
            flash("Invalid marks or database error.", "error")

        return redirect(url_for("marks"))

    students_list = query("""
        SELECT student_id, roll_no, full_name
        FROM students ORDER BY full_name
    """)

    courses_list = query("""
        SELECT course_id, course_code, course_name
        FROM courses ORDER BY course_code
    """)

    rows = query("""
        SELECT m.*, s.roll_no, s.full_name,
               c.course_code, c.course_name
        FROM marks m
        JOIN students s ON s.student_id=m.student_id
        JOIN courses c ON c.course_id=m.course_id
        ORDER BY m.exam_date DESC, m.mark_id DESC
        LIMIT 100
    """)

    return render_template(
        "marks.html",
        students=students_list,
        courses=courses_list,
        marks=rows
    )


@app.post("/marks/<int:mid>/delete")
def delete_mark(mid):
    execute("DELETE FROM marks WHERE mark_id=%s", (mid,))
    flash("Mark entry deleted.", "success")
    return redirect(url_for("marks"))


@app.route("/results")
def results():
    term = request.args.get("q", "").strip()
    where = ""
    params = ()

    if term:
        like = f"%{term}%"
        where = """
            WHERE s.roll_no LIKE %s
            OR s.full_name LIKE %s
            OR c.course_code LIKE %s
        """
        params = (like, like, like)

    rows = query(f"""
        SELECT s.roll_no, s.full_name, s.department,
               c.course_code, c.course_name,
               m.assessment, m.score, m.exam_date
        FROM marks m
        JOIN students s ON s.student_id=m.student_id
        JOIN courses c ON c.course_id=m.course_id
        {where}
        ORDER BY s.full_name, c.course_code
    """, params)

    for row in rows:
        row["grade"] = grade_for(row["score"])
        row["status"] = (
            "Pass" if float(row["score"]) >= 40
            else "Needs attention"
        )

    return render_template("results.html", results=rows, q=term)


@app.route("/results/export")
def export_results():
    rows = query("""
        SELECT s.roll_no, s.full_name, s.department,
               c.course_code, c.course_name,
               m.assessment, m.score, m.exam_date
        FROM marks m
        JOIN students s ON s.student_id=m.student_id
        JOIN courses c ON c.course_id=m.course_id
        ORDER BY s.full_name, c.course_code
    """)

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Roll No", "Student", "Department", "Course Code",
        "Course", "Assessment", "Score", "Date", "Grade", "Status"
    ])

    for row in rows:
        score = float(row["score"])
        writer.writerow([
            row["roll_no"], row["full_name"], row["department"],
            row["course_code"], row["course_name"],
            row["assessment"], score, row["exam_date"],
            grade_for(score),
            "Pass" if score >= 40 else "Needs attention"
        ])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = (
        "attachment; filename=student-results.csv"
    )
    response.headers["Content-Type"] = "text/csv; charset=utf-8"

    return response


@app.errorhandler(500)
def server_error(error):
    app.logger.exception("Application error: %s", error)
    return render_template("error.html"), 500


if __name__ == "__main__":
    print("Environment file:", ENV_FILE)
    print("MySQL password configured:", bool(DB_CONFIG["password"]))
    app.run(debug=True)
