from db.database import get_connection


def add_student(name, age, course):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO student (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    conn.close()



def get_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()

    conn.close()
    return students



def update_student(student_id, name, age, course):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE student SET name=?, age=?, course=? WHERE id=?",
        (name, age, course, student_id)
    )

    conn.commit()
    conn.close()



def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM student WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()