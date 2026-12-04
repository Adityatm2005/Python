#Question

'''Create a Python package named school_pkg with a subpackage grades.
Inside school_pkg, create math_ops.py with add(a, b) and
percentage(obtained, total), and inside school_pkg/grades, create report.py
with letter_grade(pct). Write a main.py script that imports these functions
and prints the total marks, percentage, and grade.'''

#Answer

from school_pkg.math_ops import add, percentage
from school_pkg.grades.report import letter_grade  

science = 79
maths = 100
total = 200

total_marks = add(science, maths)
pct = percentage(total_marks, total)      
grade = letter_grade(pct)

print("Total Marks: ", total_marks)
print("Percentage: ", pct)

print("Grade: ", grade) 