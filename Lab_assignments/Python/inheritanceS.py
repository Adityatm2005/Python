# 7.Write a Python program to demonstrate single inheritance between a base class and a derived class.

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