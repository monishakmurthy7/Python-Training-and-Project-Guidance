class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}.")

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def show_course(self):
        print(f"I am studying {self.course}.")

learner = Student("Ananya", "Python")
learner.introduce()
learner.show_course()

# Exercise: create an Employee class and a Manager subclass with an extra attribute.
