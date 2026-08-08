class student:

    def __init__(self,name,rollno):
        self.name = name
        self.rollno = rollno

    def show(self):
        print("name :", self.name)
        print("rollno: ", self.rollno)
        
class child(student):
    def __init__(self,name,rollno,course):
        super().__init__(name,rollno)
        self.course = course

    def show(self):
        print(self.name)
        print(self.rollno)
        print(self.course)

s1 = child("yash",101,"BCA")
s1.show()    

    