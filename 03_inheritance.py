class Animal:
    location='Australia'
    def __init__(self,name):
        self.name=name
    def speak(self):
        print ('Generic animal sound')
        
class Dog(Animal): #inheritance
    def speak(self):
        super().speak() #we are using the speak method of partent class 
        
        print('Woof!')
        
a=Animal('Dog')
# a.speak()

d=Dog("Bruno")
d.speak()
print(d.location)