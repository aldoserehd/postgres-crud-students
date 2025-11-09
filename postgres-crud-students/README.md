Students CRUD (PostgreSQL + Python)
Overview

A small Python application that connects to a PostgreSQL database and performs CRUD operations on a students table:

Create (addStudent)

Read (getAllStudents)

Update (updateStudentEmail)

Delete (deleteStudent)

Requirements

PostgreSQL and pgAdmin 4 installed

Python 3.10+ installed

VS Code (or any editor)

Database Setup (pgAdmin)

Open pgAdmin and create a database named students_db.

Open Tools → Query Tool and run db/schema.sql:

DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name  TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    enrollment_date DATE
);


In the Query Tool, run db/seed.sql:

INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES
('John', 'Doe', 'john.doe@example.com', '2023-09-01'),
('Jane', 'Smith', 'jane.smith@example.com', '2023-09-01'),
('Jim',  'Beam',  'jim.beam@example.com',  '2023-09-02');

Application Setup

Create and activate a virtual environment, then install dependencies.

python -m venv .venv
.venv\Scripts\activate
pip install "psycopg[binary]==3.2.12"


(Alternatively: pip install psycopg2-binary==2.9.11 and keep the psycopg2 version of db.py.)

Update app/db.py with your PostgreSQL password:

import psycopg

def get_connection():
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="students_db",
        user="postgres",
        password="YOUR_POSTGRES_PASSWORD"
    )

Run

From the project root:

python -m app.main


Menu:

1 Show all students

2 Add student

3 Update student email

4 Delete student

5 Exit

Demo Instructions

Show the students table in pgAdmin with the initial rows.

Run the app and demonstrate:

Add a student (Create)

Show all students (Read)

Update that student’s email (Update)

Delete that student (Delete)

After each change, refresh the table in pgAdmin to show the result.

Project Structure
app/
  __init__.py
  db.py
  main.py
db/
  schema.sql
  seed.sql
requirements.txt
README.md

Demo Video

https://youtu.be/q4xNUNvVMIQ