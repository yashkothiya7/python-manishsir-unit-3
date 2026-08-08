class a:
    def show(self):
        print("this is method from a")

class b:
    def show(self):
        print("this is method from b")

class c(a,b):
    pass

obj = c()
obj.show()

print("mro of class c:")
print(c.__mro__)