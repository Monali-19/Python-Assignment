#1)player has jersey no, name,runs,wickets and team name.getters and setters
class player:
    def __init__(self,js,n,r,w,t):
        self.jerseyName=js
        self.name=n
        self.runs=r
        self.wickets=w
        self.teamName=t
    
    def setJName(self,njs):
        self.jerseyName=njs

    def setName(self,nn):
        self.name=nn

    def setRuns(self,nr):
        self.runs=nr

    def setWickets(self,nw):
        self.wickets=nw

    def setJTName(self,nw):
        self.teamName=nw

    def getJName(self):
       return self.jerseyName
    
    def getName(self):
       return self.name
    
    def getRuns(self):
       return self.runs
    
    def getWicket(self):
       return self.wickets
    
    def getTName(self):
       return self.teamName
    
p1=player(7,"Dhoni",89,5,"CSK")
print(p1.getName())  # Dhoni



#3) create one class of your choice with min 3 attribute two are instance and 1 is class variable. 
	#create instance methods , class method and static method in it of your choice.


class book:
    libName="Library"
    def __init__(self,t,a,p):
        self.title=t
        self.author=a
        self.price=p

    def setTitle(self,nt):
        self.title=nt

    def setAuthor(self,na):
        self.title=na

    def setPrice(self,np):
        self.title=np

    def getTitle(self):
        return self.title
    
    def getAuthor(self):
        return self.author
    
    def getPrice(self):
        return self.getPrice
    
    @classmethod
    def getlibName(clss):
        return clss.libName

    @staticmethod
    def gettitle(title):
        return title.title()



b1=book("shamchi Aai","Sane Guruji",40)
print(b1.getAuthor())   #Sane Guruji
print(b1.getlibName())
print(b1.gettitle(title="shamchi aai"))
    
#2) your own decorator for function
'''
What is a decorator?
A decorator is just a function that takes another 
function as input, adds some functionality, and returns a new function.
'''

def deco(fun):
    def inner(n1,n2,n3):
        res=fun(n1,n2)
        return res+n3
    return inner

@deco
def add(n1,n2):
    res=n1+n2
    return res
print(add(3,4,5))  #12

