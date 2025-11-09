from app.db import get_connection

def getAllStudents():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT student_id, first_name, last_name, email, enrollment_date FROM students ORDER BY student_id;")
    rows = cur.fetchall()
    print("\nAll Students:")
    print("ID | First Name | Last Name | Email | Enrollment Date")
    print("-- | ---------- | --------- | ----- | ---------------")
    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]}")
    conn.close()

def addStudent(first, last, email, date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES (%s, %s, %s, %s) RETURNING student_id;",
        (first, last, email, date)
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    conn.close()
    print(f"Student added! student_id={new_id}")

def updateStudentEmail(student_id, new_email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE students SET email=%s WHERE student_id=%s;", (new_email, student_id))
    conn.commit()
    changed = cur.rowcount
    conn.close()
    print("Email updated!" if changed else "No rows updated (check student_id)")

def deleteStudent(student_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE student_id=%s;", (student_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    print("Student deleted!" if deleted else "No rows deleted (check student_id)")

def menu():
    while True:
        print("\n1) Show all  2) Add  3) Update email  4) Delete  5) Exit")
        c = input("Choose: ").strip()
        if c == "1":
            getAllStudents()
        elif c == "2":
            f = input("First name: ").strip()
            l = input("Last name: ").strip()
            e = input("Email: ").strip()
            d = input("Enrollment date (YYYY-MM-DD or blank): ").strip() or None
            addStudent(f, l, e, d)
        elif c == "3":
            i = int(input("student_id to update: ").strip())
            e = input("New email: ").strip()
            updateStudentEmail(i, e)
        elif c == "4":
            i = int(input("student_id to delete: ").strip())
            deleteStudent(i)
        elif c == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
