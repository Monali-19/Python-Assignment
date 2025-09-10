#create five classes of your choice add at least two attribute in one class using _init_ function.
class Calender:
    def __init__(self,d,d1):
        self.date=d
        self.day=d1
a1=Calender(4,'sep')
print(a1)
print(type(a1))
print(id(a1))

class home:
    def __init__(self,height,width):
        self.height1=height
        self.width1=width
h1=home(11,33)
print(type(h1))
print(id(h1))
print(h1)

class clothes:
    def __init__(self,c,b):
        self.color=c
        self.brand=b
c1=clothes('black','Zara')
print(type(c1))
print(id(c1))
print(c1)

class watch:
    def __init__(self,color,types):
        self.color=color
        self.type=types 
w1=watch('black','android')
print(type(w1))
print(id(w1))
print(w1)

class lock:
    def __init__(self,size,weight):
        self.size=size
        self.weight=weight
l1=lock(4,2)
print(type(l1))
print(id(l1))
print(l1.size)
print()