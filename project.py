import sqlite3

# Connect to database (creates file automatically)
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Create table using SQL
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    python_marks INTEGER,
    sql_marks INTEGER,
    total INTEGER,
    average REAL
)
""")

conn.commit()



# Function to add a new student
def add_student():
    print("\n--- Add New Student ---")

    name = input("Enter student name: ")
    department = input("Enter department: ")

    try:
        python_marks = int(input("Enter Python marks: "))
        sql_marks = int(input("Enter SQL marks: "))
    except ValueError:
        print("Invalid marks entered. Please enter numbers only.")
        return

    total = python_marks + sql_marks
    average = total / 2

    cursor.execute(
        "INSERT INTO students (name, department, python_marks, sql_marks, total, average) VALUES (?, ?, ?, ?, ?, ?)",
        (name, department, python_marks, sql_marks, total, average)
    )

    conn.commit()

    print("Student added successfully!")


# Function to display all students in aligned table format
def view_students():
    print("\n========== Student Records ==========")

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if len(records) == 0:
        print("No student records found.")
        return

    # Print header with spacing
    print(f"{'ID':<5}{'Name':<15}{'Department':<15}{'Python':<10}{'SQL':<10}{'Total':<10}{'Average':<10}")
    print("-" * 75)

    # Print each record aligned
    for row in records:
        print(f"{row[0]:<5}{row[1]:<15}{row[2]:<15}{row[3]:<10}{row[4]:<10}{row[5]:<10}{round(row[6],2):<10}")
       

# Function to find topper
def find_topper():
    print("\n--- Topper ---")

    cursor.execute("SELECT name, total FROM students ORDER BY total DESC LIMIT 1")
    result = cursor.fetchone()

    if result is None:
        print("No student records found.")
    else:
        print("Topper Name:", result[0])
        print("Total Marks:", result[1])




# Function to calculate class average
def show_class_average():
    print("\n--- Class Average ---")

    cursor.execute("SELECT AVG(total) FROM students")
    result = cursor.fetchone()

    if result[0] is None:
        print("No student records found.")
    else:
        print("Class Average:", round(result[0], 2))

# Function to update student marks
def update_student():
    print("\n--- Update Student Marks ---")

    student_id = input("Enter Student ID to update: ")

    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    record = cursor.fetchone()

    if record is None:
        print("Student not found.")
        return

    try:
        new_python = float(input("Enter new Python marks: "))
        new_sql = float(input("Enter new SQL marks: "))
    except ValueError:
        print("Invalid input. Enter numbers only.")
        return

    new_total = new_python + new_sql
    new_average = new_total / 2

    cursor.execute("""
        UPDATE students
        SET python_marks = ?, sql_marks = ?, total = ?, average = ?
        WHERE id = ?
    """, (new_python, new_sql, new_total, new_average, student_id))

    conn.commit()

    print("Student record updated successfully.")




# Function to delete a student
def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ")

    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    record = cursor.fetchone()

    if record is None:
        print("Student not found.")
        return

    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()

    print("Student deleted successfully.")


# Function to show total number of students
def count_students():
    print("\n--- Total Number of Students ---")

    cursor.execute("SELECT COUNT(*) FROM students")
    result = cursor.fetchone()

    print("Total Students:", result[0])


while True:
    print("\n========== Student Management System ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Find Topper")
    print("4. Show Class Average")
    print("5. Update Student")
    print("6. Delete Student")
    print("7. Total Number of Students")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        find_topper()

    elif choice == "4":
        show_class_average()

    elif choice == "5":
        update_student()

    elif choice == "6":
        delete_student()

    elif choice == "7":
        count_students()

    elif choice == "8":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")

conn.close()









































