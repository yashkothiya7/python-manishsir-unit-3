class teacher:
    def show(self):
        print("teacher details:")

class student:
    def display(self):
        print("student details:")

t = teacher()
s = student()

print("tacher has show method ?", hasattr(t,"show"))
print("tacher has display method ?", hasattr(t,"desplay"))
print("tacher has show method ?", hasattr(s,"show"))
print("tacher has display method ?", hasattr(s,"display"))