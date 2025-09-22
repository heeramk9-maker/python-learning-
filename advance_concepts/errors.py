# while True:
#     num1=int(input("Enter first number: "))
#     num2=int(input("Enter Second number: "))
#     print(f"The Sum is :{num1+num2}")
while True:
    try:
        
        num1=int(input("Enter first number: "))
        num2=int(input("Enter Second number: "))
        if num2==0:
            raise ValueError('Please dont enter zero')
        print(f"The Sum is :{num1/num2}")
        
        
    except ValueError :
        print('dont performt bad type-cast')
        
    except ZeroDivisionError:
        print('hey dont divide by zero')
        
    except Exception as e :
        print("some exception occured",e)
        
        
        