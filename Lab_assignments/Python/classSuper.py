# 12.Write a Python program where a child class invokes the parent class constructor using super().__init__().

class MCA:
    def __init__(self):
        print("This is MCA course")
        pass

class Student(MCA):
    def __init__(self):
        super().__init__()
        pass
    def whomi(self):
        print("You are a Student")

adi = Student()
adi.whomi()