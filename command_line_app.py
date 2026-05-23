import sqlite3

# connecting to the database

connection = sqlite3.connect("school.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Creating the students table

cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade INTEGER NOT NULL,
            gpa REAL
    )
""")

# Inserting data before we can interact with it

student_data = [
    ("John", 6, 2.9),
    ("Alex", 5, 3.2),
    ("Mike", 4, 1.2),
    ("Lucky", 6, 4.7),
    ("Allissa", 5, 4.6),
    ("Ava", 4, 4.3),
]

cursor.executemany("""
        INSERT OR IGNORE INTO students (name, grade, gpa)
        Values (?, ?, ?)
""", student_data)

connection.commit()

# Applying Crud operations in orderw

# Create

def add_student(name, grade, gpa):
    cursor.execute("""
            INSERT INTO students (name, grade, gpa)
            VALUES (?, ?, ?)
    """, (name, grade, gpa))
    connection.commit()

# Read

def get_all_students():
    cursor.execute("SELECT * FROM students")

    for row in cursor.fetchall():
        print(f"ID#{row[0]} Student: {row[1]} | Grade: {row[2]} | Current gpa: {row[3]}")

def get_student_by_id(students_id):
    cursor.execute("SELECT name, gpa FROM students WHERE id = ?", (students_id,))

    row = cursor.fetchone()
    if row:
        print(f"Name: {row[0]} | gpa: {row[1]}")
    else:
        print("No user corresponds to that ID")

# Update

def update_student_gpa(student_id, new_gpa):
    cursor.execute("UPDATE students SET gpa = ? WHERE id = ?", (new_gpa, student_id))

    connection.commit()

# Delete
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))

    connection.commit()

# making the file a command line app

def main():
    while True:
        print("\nStudent Roster Manager")
        print(
        "\n1. Add a student"
        "\n2. View all students"
        "\n3. Update a student's GPA"
        "\n4. Delete a student"
        "\n5. Quit"
        )
        try:
            user_choice = int(input("Please enter a valid choice: "))
        except:
            print("That's not a valid number! Please try again.")
        if user_choice == 1:
            add_student(input("Name: "), int(input("Grade: ")), float(input("gpa: ")))
        elif user_choice == 2:
            print ("\n=== All Students ===")
            get_all_students()
        elif user_choice == 3:
            update_student_gpa(int(input("student id: ")), float(input("new gpa: ")))
        elif user_choice == 4:
            delete_student(int(input("Student id: ")))
        elif user_choice == 5:
            break
        else:
            print("Invalid choice! Please try again!")
    connection.close()
    


if __name__ == "__main__":
    main()
