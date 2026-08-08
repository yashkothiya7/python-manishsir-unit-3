class parent:
   
    def show(self):
        print("this is parent class!")

class child(parent):
    def show(self):
        print("this is child class!")

p1 = parent()
c1 = child()

p1.show()
c1.show()