class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f'Person(name={self.name}, age={self.age})'

    def __repr__(self):
        return f'Person(name={self.name!r}, age={self.age!r})'
    
    def __len__(self):
        return len(self.name)

# p = Person("Alice", 30)
# print(p.name, p.age)  # Alice 30


p=Person('Alice',30)
print(str(p))
print(repr(p))
print(p)
print(len(p))