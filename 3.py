# Write a program to store data into instances using
# mutator methods and to retrieve data from the
# instances using accessor methods.

class student:
     #setters
    def setter(self,name,roll_no,course):
        self.name = name
        self.roll_no = roll_no
        self.course = course


#getters
    def get_name(self):
        return self.name
    def get_roll_no(self):
        return self.roll_no
    def get_course(self):
        return self.course
    
s1 = student()
s1.setter("yash",111,"bca")

print("name: ",s1.get_name())
print("roll no.: ",s1.get_roll_no())
print("course: ",s1.get_course())


