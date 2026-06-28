students = [
    "Alice - Computer Science",
    "Bob - Information Systems",
    "Desire - Computer Science",
]

with open("students.txt", "w") as file:
    for student in students:
        file.write(student + "\n")
print("File created.")

with open("students.txt", "a") as file:
    file.write("Carol - Software Engineering\n")
print("New student added.")

with open("students.txt", "r") as file:
    print("\n--- Student List ---")
    for line in file:
        print(line.strip())