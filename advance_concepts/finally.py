num1=int(input("Enter first number: "))
num2=int(input("Enter Second number: "))

try:
    c=num1/num2
    print(c)    
except Exception as e:
    print("some exception occured",e)   
finally:
    print("I will execu1te no matter what")