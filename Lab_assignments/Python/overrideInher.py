# 8.Write a Python program to demonstrate method overriding in inheritance.

class Course:
  def __init__(self):
    print("This is MCA Course")
  def MCA(self):
    print("MCA include 6 Subjects")
class Other(Course):
  def __init__(self):
    print("This is MBA Course")
  def MCA(self):
    print("MBA include 8 Subjects")

student = Other()
student.MCA()