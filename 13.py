class adition:
    def __init__(self,x,y):
        self.p = x
        self.q = y

    def __add__(self,other):
        return adition(self.p + other.p, self.q + other.q)
    
    def display(self):
        print("x(10+20) = :", self.p)
        print("y(30+40) = :", self.q)

a = adition(10,20)
b = adition(30,40)

c = a + b

c.display()

