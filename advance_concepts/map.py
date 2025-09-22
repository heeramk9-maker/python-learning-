# def square(x):
#     return x * x

# number =[2,4,1,5,7,4,9,2,3,8,6]

# new =list(map(square,number))

# print(new)

number =[2,4,1,5,7,4,9,2,3,8,6,10,12,15,18] 

new=list(map(lambda x:x*x , number))
print(list(new))