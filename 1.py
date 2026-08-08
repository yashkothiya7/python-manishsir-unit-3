# Write a program to create a Student class with a
# constructor having more than one parameter. Also
# create a method named display() to view the student
# details.


class student:
    def __init__(self,name,roll_no,course):
        self.name = name
        self.roll_no = roll_no
        self.course = course


    def show(self):
        print("name: ", self.name)
        print("roll_no: ", self.roll_no)
        print("course: ", self.course)

s1 = student("yash",111,"bca")

s1.show()

    