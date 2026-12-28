# student-record-app
A small python project that can be used to store simple details of student and modify saved records





# Writing Student records into a CSV file

with open("students_record.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["student id", "name", "age", "course" ]
    )

    writer.writeheader()
    writer.writerows(student)

What happens;
1. open() opens the CSV file
2. "students.csv" is the filename
3. "w" means write mode
4. newline="" prevents unwanted blank lines in some environments
5. DictWriter() creates a writer that understands dictionaries.
6. fieldnames specifies the column headings
7.writeheader() writes the headings
8. writerows(students) writes all the student dictionaries into the file


# Reading student records from CSV

with open("students_records.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for student in reader:
    students.append(student)


