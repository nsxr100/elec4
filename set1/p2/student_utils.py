# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P2 | 2026-11-22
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
