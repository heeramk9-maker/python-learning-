# def is_greater_then_9(x):
#     if x> 9:
#         return True
#     else :
#         return False 
    
# number =[2,4,1,5,7,4,9,2,3,8,6,10,12,15,18] 
# new =list(filter(is_greater_then_9,number))
# print(new)

number =[2,4,1,5,7,4,9,2,3,8,6,10,12,15,18]
new =list(filter(lambda x: x>9 ,number))
print(new)