# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P1 | 2026-11-22
def average(grades):
    total = 0
    for grade in grades:
        total += grade
    return total / len(grades)

def highest(grades):
    best = grades[0]
    for grade in grades:
        if grade > best:
            best = grade
    return best

def lowest(grades):
    smallest = grades[0]
    for grade in grades:
        if grade < smallest:
            smallest = grade
    return smallest

def status(grades):
    if average(grades) >= 75:
        return "PASS"
    return "FAIL"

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
    print("Kyerbie Adam Bautista | IV-BSIT C | P1 - Grade summary")
    grades = []
    while True:
        print("\n1. Enter grades\n2. Show report\n3. Exit")
        choice = input("Choice: ")
        if choice == "1":
            grades = enter_grades()
        elif choice == "2":
            if not grades:
                print("No grades entered.")
                continue
            print(f"Average: {average(grades):.2f}")
            print("Highest:", highest(grades))
            print("Lowest:", lowest(grades))
            print("Status:", status(grades))
        elif choice == "3":
            return
        else:
            print("Choose 1, 2, or 3.")

if __name__ == "__main__":
    main()

# Variables created inside functions are local to those functions.
# The grade collection in main is passed as a parameter to each calculation.
# A global variable would be created outside the functions and shared at module level.
# This program keeps its changing grade collection local rather than using a global list.
