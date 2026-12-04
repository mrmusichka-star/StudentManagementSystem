students = ["Tunar", "Shahin", "Omar"]
grades = [90, 75, 85]

def add_student(student, grade):
    if student in students:
        print("Student already exists")
        return
    if grade < 0 or grade > 100:
        print("Grade must be between 0 and 100")
        return
    else:
        students.append(student)
        grades.append(grade)
        print(f"Student {student} with grade {grade} added successfully.")

def show_students():
    print("STUDENTS: ")
    for i, grade in zip(students, grades):
        print(f"Student: {i}, Grade: {grade}")

def find_student(student):
    fstudent = student.lower().capitalize()
    if fstudent in students:
        index = students.index(fstudent)
        print(f"Student: {fstudent}, Grade: {grades[index]}")
    else:
        print("Student not found")

def change_grade(student, new_grade):
    fstudent = student.lower().capitalize()
    if fstudent in students:
        index = students.index(fstudent)
        grades[index] = new_grade
        print(f"Grade for student {fstudent} changed to {new_grade}")
    else:
        print("Student not found")
def delete_student(student):
    fstudent = student.lower().capitalize()
    if fstudent in students:
        index = students.index(fstudent)
        del students[index]
        del grades[index]
        print(f"Student {fstudent} deleted successfully.")
    else:
        print("Student not found")
def average_grade():
    if len(grades) == 0:
        print("No students in the list.")
        return
    avg = sum(grades) / len(grades)
    print(f"Average grade: {round(avg, 2)}")
def menu():
        print(f"""
**************Menu of the programm**************
        1. Add Student
        2. Show all students
        3. Find the Student
        4. Change the grade
        5. Remove the Student
        6. Calculate an average grade
        0. Exit""")
        while True:
            try:
                choice = int(input("Enter the number 0-6: "))
            except ValueError:
                print("The type is not int!")
                continue
            if choice == 1:
                student = input("Enter the name of a student: ")
                try:
                    grade = float(input("Enter the grade: "))
                except ValueError:
                    print("The type is not float!")
                    continue
                add_student(student, grade)
            elif choice == 2:
                show_students()
            elif choice == 3:
                student = input("Enter the name of a student: ")
                find_student(student)
            elif choice == 4:
                student = input("Enter the name of a studenta: ")
                try:
                    new_grade = float(input("Enter the new grade: "))
                except ValueError:
                    print("vveli ne cislo!")
                    continue
                change_grade(student, new_grade)
            elif choice == 5:
                student = input("Enter the name of a student: ")
                delete_student(student)
            elif choice == 6:
                average_grade()
            elif choice == 0:
                print("Exiting program.")
                break
menu()


 
