import student
# import student from student

def show():
        print("student details :")
        print("name : ", s1.getname())
        print("id : ",s1.getid())
        print("marks : ",s1.getmarks())

s1  = student.student()
# s1 = student()

s1.setname("yash")
s1.setid(101)
s1.setmarks(99)

show()
