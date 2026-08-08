# Write a program to demonstrate the use of instance and
# class/static variables
class student:

    college_name = "PICA"
    def __init__(self,name,roll_no,course):
        self.name = name
        self.roll_no = roll_no
        self.course = course


    def show(self):
        print("name: ", self.name)
        print("roll_no: ", self.roll_no)
        print("course: ", self.course)
        print("college_name: ",self.college_name )


s1 = student("yash",111,"bca")
s1.college_name = "LJ"
s1.show()

    