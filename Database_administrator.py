import sqlite3

# Connect to the database

conn = sqlite3.connect("Student.db")
cursor = conn.cursor()

# Create a Student Table

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT NOT NULL,
        age TEXT NOT NULL
    )
""")

conn.commit()

# Add a new student in database

def add_student():
    name = input("Please enter student's name: ")
    address = input("Please enter your address: ")
    age = int(input("Please enter your age: " ))

    cursor.execute(
        "INSERT INTO students (name, address, age) VALUES(?, ?, ?)",        # ? is used as a placeholder for input
        (name, address, age)
    )

    conn.commit()           # Save the changes

    print("Student added successfully.")

# Update the student's information using their ID

def update_student():
    student_id = int(input("Please enter student ID: "))
    address = input("Please enter updated address: ")
    age = int(input("Please enter updated age: "))

    cursor.execute(
        "UPDATE students SET address = ?, age = ?, WHERE id = ?"
        (address, age, student_id)
    )

    conn.commit()

# Check if a student was updated

    if cursor.rowcount > 0:
        print("Student information was successfully updated.")
    else:
        print("Student information not found.")

# Delete Student 

def delete_student():
    student_id = int(input("Please enter student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student information was successfully delete.")
    else:
        print("Student information not found.")

# Query Student Information
def query_student():
    name = input("Please enter student's name: ")

    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (name,)
    )

# Get all matching student records

    students = cursor.fetchall()

# Display student information

    if students:
        for student in students:
            print("\nStudent ID:", student[0])
            print("Name:", student[1])
            print("Address:", student[2])
            print("Age:", student[3])
    else:
        print("Student infromation not found.")

# Main menu
while True:
    print("\n===== YooBee Student Management System =====")
    print("1. Add New Student")
    print("2. Update Student Information")
    print("3. Delete Student")
    print("4. Query Student Information")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        update_student()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        query_student()

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")

# Close database connection
conn.close()
