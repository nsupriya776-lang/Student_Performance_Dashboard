
import sqlite3

DATABASE = "database.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            roll_number TEXT NOT NULL UNIQUE,
            english INTEGER NOT NULL,
            mathematics INTEGER NOT NULL,
            science INTEGER NOT NULL,
            computer INTEGER NOT NULL,
            social_science INTEGER NOT NULL,
            total INTEGER NOT NULL,
            percentage REAL NOT NULL,
            grade TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_student(student):
    connection = get_connection()

    connection.execute("""
        INSERT INTO students (
            student_name, roll_number,
            english, mathematics, science,
            computer, social_science,
            total, percentage, grade
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student["student_name"],
        student["roll_number"],
        student["english"],
        student["mathematics"],
        student["science"],
        student["computer"],
        student["social_science"],
        student["total"],
        student["percentage"],
        student["grade"]
    ))

    connection.commit()
    connection.close()


def get_all_students():
    connection = get_connection()

    students = connection.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return students


def delete_student(student_id):
    connection = get_connection()

    connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()
