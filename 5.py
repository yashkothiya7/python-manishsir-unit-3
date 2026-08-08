# Write a program to create a static method that counts
# the number of instances created for a class.


class student:
  count = 0


  def __init__(self,name):
    self.name = name
    student.count += 1
  
  
  @staticmethod
  def showcount():
    print("the no of instance :" ,student.count)

s1 = student("yash")
s2 = student("om")
s3 = student("taksh")
s4 = student("parth")

student.showcount()

