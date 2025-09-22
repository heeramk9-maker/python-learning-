class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y    
        
    def sum(self,p):
        return Point((self.x+p.x),(self.y+p.y))
        
    def print_point(self):
        print('x:',self.x,'y:',self.y)
        
    def __add__(self,p):
        return Point((self.x+p.x),(self.y+p.y))
p1=Point(3,2)
p2=Point(1,7)

# p=p1.sum(p2)
p=p1+p2 # we overloaded the + operator by writting __addd__ function 
p.print_point()