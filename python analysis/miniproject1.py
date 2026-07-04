numofstudents = int(input("Enter the number of students: "))

#data storage
studentdata = []

#inserting data
for i in range(numofstudents):
    print(f"\nEnter the details of student {i+1}")

    name = input("Name: ")
    rollno = int(input("Roll Number: "))
    marks = int(input("Marks: "))

    if marks > 95:
        grade = "A+"
    elif marks > 80:
        grade = "B"
    elif marks > 60:
        grade = "C"
    elif marks >= 33:
        grade = "D"
    else:
        grade = "F"

    student = {
        "name": name,
        "rollno": rollno,
        "marks": marks,
        "grade": grade
    }

    studentdata.append(student)
    #data printing
print("all students data: \n")
for s in studentdata:
    print("\nAll Students Data:\n")

for s in studentdata:
    print(f"Name: {s['name']}")
    print(f"Roll No: {s['rollno']}")
    print(f"Marks: {s['marks']}")
    print(f"Grade: {s['grade']}")
    print("-" * 30)
    
#passed student
print("\nstudent who are passed: ")
for s in studentdata:
    if s['marks']>=33:
        print(f"{s['name']} - Marks: {s['marks']}")
       