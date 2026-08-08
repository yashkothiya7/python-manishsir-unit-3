class father():
    def father_info(self):
        print("father : farmer")

class mother():
    def mother_info(self):
      print("mother : homemaker")

class child(father,mother):
    def child_info(self):
          print("child : student")

c1 = child()
c1.child_info()
c1.father_info()
c1.child_info()