import csv # to import csv 

students = []



def add_student():
    print("================================")

    student_id = generate_student_id()
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course: ")

    student = {
        "student_id" : student_id,
        "name" : name,
        "age" : age,
        "course" : course
    }

    students.append(student)

    print("================================")
    return("Student registered sucessfully")


def save_students(students):
    with open("students_record.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["student_id", "name", "age", "course" ]
        )

        writer.writeheader()
        writer.writerows(students)


def add_student_count():
    count = int(input("How many students do you want to add? "))
    for i in range(count):      
        print(add_student())

    save_students(students)
    return f"{count} has been added "



def generate_student_id():
    try:
        with open("student_counter.txt", "r") as file:
            content = file.read().strip()
            next_number = int(content) 

    except (FileNotFoundError, ValueError):
        next_number = 1

    student_id = f"STU{next_number:03d}"

    with open("student_counter.txt", "w") as file:
        file.write(str(next_number + 1))

    return student_id


def display_all_students():
    if not students:
        print("No student records found")
    else:
        for student in students:
            print("================================")
            print(student["student_id"])
            print(student["name"])
            print(student["age"])
            print(student["course"])
            print("================================")
    return(f"{len(students)} is on record")

    
def menu_option(x):
    if x in range(1,7):
        if x == 1:  
          return add_student_count()
        
        elif x == 2:
            return display_all_students()
        
        elif x == 3:
            return("Search Student")
        
        elif x == 4:
            return("Update Student")
        
        elif x == 5:
            return("Delete Student ")
        
        elif x == 6:
            return("you are quitting this application")
        
    elif x not in range(1,7):
        return("Invalid Menu selection")

       


while True :
    print("===============================")
    print("   STUDENT RECORD MANAGEMENT   ")
    print("===============================")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student ")
    print("6. Exit")

    try:
        choice = int(input("Enter Your Choice: "))
        print(menu_option(choice))
        if choice == 6:
            break                
    except ValueError:
        print("Invalid input")




    




