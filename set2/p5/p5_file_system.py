# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P5 | 2026-11-22
import csv
from pathlib import Path
FILE = Path(__file__).with_name("students.txt")

def load():
    records = []
    try:
        with open(FILE, encoding="utf-8", newline="") as file:
            for row in csv.reader(file, delimiter=";"):
                if len(row) == 4:
                    records.append({"id": row[0], "name": row[1], "section": row[2], "average": float(row[3])})
    except FileNotFoundError:
        print("Starting a new student file.")
    return records

def save(records):
    with open(FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        for student in records:
            writer.writerow([student["id"], student["name"], student["section"], student["average"]])

def text(prompt):
    value = input(prompt).strip()
    while not value:
        print("This field cannot be empty.")
        value = input(prompt).strip()
    return value

def grade():
    while True:
        try:
            value = float(input("General average (0-100): "))
            if 0 <= value <= 100:
                return value
            raise ValueError
        except ValueError:
            print("Invalid average. Enter a number from 0 to 100.")

def find(records, student_id):
    for student in records:
        if student["id"].lower() == student_id.lower():
            return student
    return None

def show(records):
    for student in records:
        print(student["id"], student["name"], student["section"], student["average"], sep=" | ")
    print("Total:", len(records))

def details(student_id):
    return {"id": student_id, "name": text("Name: "), "section": text("Course/section: "), "average": grade()}

def main():
    print("Kyerbie Adam Bautista | P5 | IV-BSIT C | semicolon records")
    try:
        records = load()
    except (OSError, ValueError) as error:
        print("Cannot load saved records:", error)
        return
    while True:
        choice = input("1 Add | 2 Display | 3 Search | 4 Update | 5 Exit: ")
        try:
            if choice == "1":
                student_id = text("ID: ")
                if find(records, student_id):
                    print("ID already exists.")
                else:
                    records.append(details(student_id))
                    save(records)
                    print("Saved.")
            elif choice == "2": show(records)
            elif choice in ("3", "4"):
                student = find(records, text("ID to find: "))
                if student is None: print("Not found.")
                elif choice == "3": show([student])
                else:
                    student.update(details(student["id"]))
                    save(records)
                    print("Updated and saved.")
            elif choice == "5": return
            else: print("Invalid option.")
        except OSError as error:
            print("Could not save:", error)

if __name__ == "__main__":
    main()
