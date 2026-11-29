# Full name: Adam [ADD YOUR FULL NAME]
# IV-BSIT C | P8 | 2026-11-22
class Person:
    def __init__(self, name, age):
        self.name, self.age = name, age
    def introduce(self):
        return f"Hello, I am {self.name}. I am {self.age}."

class Student(Person):
    def __init__(self, name, age, section):
        super().__init__(name, age)
        self.section = section
    def introduce(self):
        return f"Student {self.name}, age {self.age}, from {self.section}."

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
    def introduce(self):
        return f"Teacher {self.name}, age {self.age}, teaches {self.subject}."

def main():
    print("Kyerbie Adam Bautista | P8 | IV-BSIT C")
    people = [Person("Ari", 25), Student("Bea", 21, "IV-BSIT C"), Teacher("Cal", 38, "Python")]
    for person in people: print(person.introduce())

# Both child classes inherit the common name and age attributes.
# super initializes these attributes in Person.
# The children override introduce with messages related to their roles.
# Calling introduce in one loop demonstrates polymorphism.

if __name__ == "__main__":
    main()
