# def marks(**kwargs):
#     for items in kwargs.items():
#         print(items)
        
# marks(subbu=34,chubbu=55,gabbu=99)


def func1(*args,**kwargs):
    print(args)
    print(kwargs)
    
func1(1,2,3,4,5,name='subbu',gabbu=99)