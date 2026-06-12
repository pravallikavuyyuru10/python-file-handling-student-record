with open("student.txt", "w") as file:
    file.write("Name: Priya")
    file.write("\nAge: 20")
    file.write("\nCourse: CSE")
with open("student.txt", "r") as file:
   print(file.read())
