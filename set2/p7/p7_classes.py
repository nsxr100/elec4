# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P7 | 2026-11-22
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.set_grade(grade)
    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            raise ValueError("Grade must be 0-100.")
        self.__grade = grade
    def get_grade(self):
        return self.__grade
    def update(self, name, grade):
        self.set_grade(grade)
        self.name = name
    def display(self):
        print(self.name, "-", self.get_grade())

class Subject:
    def __init__(self, title):
        self.title = title

class Section:
    def __init__(self, name, subject):
        self.name, self.subject = name, subject
        self.students = []
    def add(self, student):
        self.students.append(student)
    def display(self):
        print(self.name, "/", self.subject.title)
        for student in self.students: student.display()

def main():
    print("Kyerbie Adam Bautista | IV-BSIT C | P7 - Classroom")
    room = Section("IV-BSIT C", Subject("Python Programming"))
    for name, grade in [("Alice", 81), ("Bruno", 87), ("Celine", 92)]:
        room.add(Student(name, grade))
    print("Before:")
    room.students[0].display()
    room.students[0].update("Alice Cruz", 89)
    print("After:")
    room.students[0].display()
    try: room.students[0].set_grade(150)
    except ValueError as error: print("Rejected:", error)
    room.display()

if __name__ == "__main__":
    main()
