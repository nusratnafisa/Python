#function: a function is a block of code that performs a specific task whenever it is called .
#built in function: min(),max(),len(),sum(),type(),range(),dict(),tuple(),list(), set(), print()
#user define: 
#     def 'function name' (argumnents):
#       --------------------
#        return ' something' or print('something')
def cal_Gmean(a,b):
    mean= (a*b)/(a+b)
    print(mean)

c=8
d=9
cal_Gmean(c,d)

def print_maximum(a,b):
    if(a>b):
        return a
    else:
        return b
    
print('maximum number is ',print_maximum(c,d))

# amra jokhon function toiri korte chai but er vhitore apatoto kichu dite chai nah pore dite chai tokhonn pass likhte pari.
def lesser(a,b):
    pass 
