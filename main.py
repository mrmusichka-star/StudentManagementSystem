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
**************Меню программы**************
        1. Добавить студента
        2. Показать всех студентов
        3. Найти студента
        4. Изменить оценку
        5. Удалить студента
        6. Средний балл
        0. Выход""")
        while True:
            try:
                choice = int(input("vvedite cislo 0-6: "))
            except ValueError:
                print("vveli ne cislo!")
                continue
            if choice == 1:
                student = input("vvedite imya studenta: ")
                try:
                    grade = float(input("vvedite otsenku: "))
                except ValueError:
                    print("vveli ne cislo!")
                    continue
                add_student(student, grade)
            elif choice == 2:
                show_students()
            elif choice == 3:
                student = input("vvedite imya studenta: ")
                find_student(student)
            elif choice == 4:
                student = input("vvedite imya studenta: ")
                try:
                    new_grade = float(input("vvedite novuyu otsenku: "))
                except ValueError:
                    print("vveli ne cislo!")
                    continue
                change_grade(student, new_grade)
            elif choice == 5:
                student = input("vvedite imya studenta: ")
                delete_student(student)
            elif choice == 6:
                average_grade()
            elif choice == 0:
                print("Exiting program.")
                break
menu()


 
