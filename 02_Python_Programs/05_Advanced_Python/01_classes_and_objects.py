class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def introduce(self):
        print(f"My name is {self.name}; I am learning {self.course}.")

student_one = Student("Ananya", "Python")
student_one.introduce()

# Exercise: create a Book class with title and author attributes and a display() method.
