class Dog:
    
    def __init__(self, name='Unknown',breed='Mixed'):
        self.name=name
        self.breed=breed
        
dog1=Dog()
print('Dog1:',dog1.name,dog1.breed)
dog2=Dog(name='Tommy')
print('Dog2:',dog2.name,dog2.breed)
dog3=Dog(name='JIMMY',breed='Bulldog')
print('Dog3:',dog3.name,dog3.breed)