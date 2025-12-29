import mysql.connector
from mysql.connector import Error
import sys


# ---------------- CONNECTION ----------------
def create_connection(host, user, password, database=None):
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            connection_timeout=10
        )
        if conn.is_connected():
            print("✅ Connected to MySQL")
            return conn
    except Error as e:
        print("❌ Connection error:", e)
        return None


# ---------------- DATABASE ----------------
def create_database(conn):
    if conn is None:
        sys.exit(1)

    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS SCHOOLDB")
    conn.commit()
    print("✅ Database ready")


# ---------------- TABLES ----------------
def create_tables(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS STUDENTS (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            grade VARCHAR(10)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS CLASSES (
            class_id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            score INT,
            FOREIGN KEY (student_id) REFERENCES STUDENTS(id)
            ON DELETE CASCADE
        )
    """)

    conn.commit()
    print("✅ Tables ready")


# ---------------- RESET ----------------
def reset_tables(conn):
    cursor = conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS=0")
    cursor.execute("DROP TABLE IF EXISTS CLASSES")
    cursor.execute("DROP TABLE IF EXISTS STUDENTS")
    cursor.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print("✅ Tables dropped (fresh start)")


# ---------------- INSERT ----------------
def insert_data(conn):
    cursor = conn.cursor()

    students = [
        ('Aish', 21, 'Btech'),
        ('Kalyani', 21, 'Btech'),
        ('Denny', 24, 'Diploma')
    ]

    cursor.executemany(
        "INSERT INTO STUDENTS (name, age, grade) VALUES (%s, %s, %s)",
        students
    )

    cursor.execute("SELECT id, name FROM STUDENTS")
    student_ids = {name: sid for sid, name in cursor.fetchall()}

    classes = [
        (student_ids['Aish'], 85),
        (student_ids['Kalyani'], 90),
        (student_ids['Denny'], 78)
    ]

    cursor.executemany(
        "INSERT INTO CLASSES (student_id, score) VALUES (%s, %s)",
        classes
    )

    conn.commit()
    print("✅ Sample data inserted")


# ---------------- DISPLAY ----------------
def display_data(conn):
    cursor = conn.cursor()

    print("\n--- STUDENT SCORES ---")
    cursor.execute("""
        SELECT s.name, c.score
        FROM STUDENTS s
        JOIN CLASSES c ON s.id = c.student_id
    """)
    for row in cursor.fetchall():
        print(row)


# ---------------- UPDATE & DELETE ----------------
def update_student_grade(conn):
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE STUDENTS SET grade=%s WHERE name=%s",
        ("Mtech", "Aish")
    )

    cursor.execute(
        "DELETE FROM STUDENTS WHERE name=%s",
        ("Denny",)
    )

    conn.commit()
    print("✅ Records updated and deleted")


# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("\n==== PYTHON DBMS PROGRAM STARTED ====\n")

    USER = "root"
    PASSWORD = "Mgayatri@123"

    server = create_connection("localhost", USER, PASSWORD)
    create_database(server)
    server.close()

    db_conn = create_connection("localhost", USER, PASSWORD, "SCHOOLDB")

    reset_tables(db_conn)     # IMPORTANT
    create_tables(db_conn)
    insert_data(db_conn)
    display_data(db_conn)
    update_student_grade(db_conn)
    display_data(db_conn)

    db_conn.close()
    print("\n==== PROGRAM COMPLETED SUCCESSFULLY ====")
