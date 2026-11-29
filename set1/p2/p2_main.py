# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P2 | 2026-11-22
import student_utils
from student_utils import highest, lowest
from datetime import date

def enter_grades():
    while True:
        try:
            count = int(input("How many grades? "))
            if count > 0:
                break
        except ValueError:
            pass
        print("Use a positive whole number.")
    grades = []
    while len(grades) < count:
        try:
            grade = float(input(f"Grade {len(grades) + 1}: "))
            if not 0 <= grade <= 100:
                raise ValueError
            grades.append(grade)
        except ValueError:
            print("Only numbers from 0 to 100 are allowed.")
    return grades

def main():
    print("Kyerbie Adam Bautista | IV-BSIT C | P2 - Module report")
    values = enter_grades()
    print("Report date:", date.today())
    print("Average:", round(student_utils.average(values), 2))
    print("Highest:", highest(values))
    print("Lowest:", lowest(values))
    print("Status:", student_utils.status(values))

if __name__ == "__main__":
    main()
