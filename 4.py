class student:

    college = "pica"
    def __init__(self,name,rollno):
        self.name = name
        self.rollno = rollno

    @classmethod
    def changecollege(cls,new_college):
        cls.college = new_college


    def show(self):
        print("name :", self.name)
        print("rollno: ", self.rollno)
        print("college: ", student.college)

s1 = student("yash",111)
s2 = student("om",112)

s1.show()
s2.show()

s1.changecollege("lj")

print("after using class method:")
s1.show()
s2.show()
        
        
        
        
        
       
