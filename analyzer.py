import json
import os

DATA_FILE = "data.json"


# Load students from file
def load_students():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}


# Save students to file
def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)


# Add a new student
def add_student(name, marks):
    students = load_students()
    if name in students:
        return f"{name} already exists!"
    if marks < 0 or marks > 100:
        return "Marks must be between 0 and 100"
    students[name] = {"marks": marks, "grade": get_grade(marks)}
    save_students(students)
    return f"{name} added successfully!"


# Calculate grade
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"


# Show all students
def show_all():
    students = load_students()
    if not students:
        return "No students found!"
    print("\n--- All Students ---")
    for name, details in students.items():
        print(f"{name} | Marks: {details['marks']} | Grade: {details['grade']}")
    return ""


# Find topper
def find_topper():
    students = load_students()
    if not students:
        return "No students found!"
    topper = max(students, key=lambda n: students[n]["marks"])
    return f"Topper: {topper} with {students[topper]['marks']} marks"


# Calculate average
def calculate_average():
    students = load_students()
    if not students:
        return "No students found!"
    total = sum(s["marks"] for s in students.values())
    avg = total / len(students)
    return f"Class Average: {avg:.2f} marks"


# Pass fail list
def pass_fail():
    students = load_students()
    if not students:
        return "No students found!"
    passed = [n for n, s in students.items() if s["marks"] >= 50]
    failed = [n for n, s in students.items() if s["marks"] < 50]
    print(f"\nPassed ({len(passed)}): {', '.join(passed)}")
    print(f"Failed ({len(failed)}): {', '.join(failed) if failed else 'None'}")
    return ""


# Generate report
def generate_report():
    students = load_students()
    if not students:
        return "No students found!"
    with open("report.txt", "w") as f:
        f.write("=== Student Result Report ===\n\n")
        for name, details in students.items():
            line = f"{name} | Marks: {details['marks']} | Grade: {details['grade']}\n"
            f.write(line)
        f.write(f"\n{find_topper()}\n")
        f.write(f"{calculate_average()}\n")
    return "Report saved to report.txt!"