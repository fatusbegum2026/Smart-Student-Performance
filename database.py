import sqlite3



def connect_db():
    return sqlite3.connect("student.db")

def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        semester TEXT,
        study_hours REAL,
        attendance REAL,
        previous_marks REAL,
        assignment_marks REAL,
        sleep_hours REAL
    )
    """)

    conn.commit()
    conn.close()

def add_user(username, password_hash):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()

       

def get_user(username):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT username, password_hash FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()
    conn.close()

    return user


def add_student(data):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO students
    (name, semester, study_hours, attendance,
     previous_marks, assignment_marks, sleep_hours)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()


def get_students():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()
    conn.close()

    return records