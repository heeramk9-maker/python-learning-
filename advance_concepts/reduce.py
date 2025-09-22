from functools  import reduce
number=[1,2,3,4,5,6]

def sum(a,b):
    return a+b

c= reduce(sum,number)
print(c)