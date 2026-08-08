class person():
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno

    def show(self):
        print("name:",self.name)
        print("roll no:",self.rollno)

class teacher(person):
    def __init__(self,name,course,rollno):
        super().__init__(name,rollno)
        self.course = course

    def show_teacher(self):
        print("course:",self.course)

class student(teacher):
    def __init__(self,subject,name,rollno,course):
        super().__init__(name,rollno,course)
        self.subject=subject
    
     
    def show_student(self):
        print("subject:",self.subject)
        print("name:",self.name)
        print("rollno", self.rollno)

s1 = student("python","yash",101,"bca")
s1.show_student()
        
