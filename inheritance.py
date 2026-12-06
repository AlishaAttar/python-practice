class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

    def show(self):
        self.display()
        print("Roll:", self.roll)


s1 = Student("Amit", 101)
s1.show()