# 7.Write a Python program to demonstrate single inheritance between a base class and a derived class.

class MCA:
    def __init__(self):
        pass
    def mycourse(self):
        print("This is MCA course")

class Student(MCA):
    def __init__(self):
        pass
    def whomi(self):
        print("You are a Student")
        self.mycourse()
adi = Student()
adi.whomi()