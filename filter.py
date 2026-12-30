import json
import csv

with open("students.json", "r") as file:
    students = json.load(file)

passed = []

for student in students:
    if student["marks"] >= 50:
        student["status"] = "Pass"
        passed.append(student)

with open("filtered.json", "w") as file:
    json.dump(passed, file, indent=4)

with open("filtered.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "marks", "status"]
    )
    writer.writeheader()
    writer.writerows(passed)

with open("summary.txt", "w") as file:
    file.write(f"Total Students: {len(students)}\n")
    file.write(f"Passed Students: {len(passed)}\n")
    file.write(f"Failed Students: {len(students) - len(passed)}\n")

print("Data filtering completed successfully!")