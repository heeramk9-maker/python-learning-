class Employee:
    
    def __init__(self,salary,name,bond):
        self.get_salary=salary
        self.name=name
        self.bond=bond
        
    
    def get_salary(self): #self is the reference to the current instance of the class
        return self.salary
    

# e1=Employee()
# print('Employee 1 salary',e1.get_salary())

# e2=Employee()
# print('Employee 2 salary',e2.get_salary())

e3=Employee(34000,'John',5)
print(e3)
print(e3.get_salary)
print(dir(e3))
 