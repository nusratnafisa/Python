#string input : normal input niye data nile seita string akare input hoy .tai onno data nite gele tpecast kora lage.
name=input("enter your name :")
print(name)

#int input:
age=int (input("enter your age:"))
print(age)

#float input :
height= float(input("enter your height:"))
print(height)

#list input: eikhane input string akare jache
list1 = input ("enter elements seperated by space :").split()
print(list1)

#list e integer input nibo :
data=[]
for x in range(6):
    n= int(input("enter number:"))
    data.append(n)
print(data)
#map: eikhane je value gula newa hoi tah eksathe typecast kora jay.
list2= list(map(int,input("enter comma seperated integer numbers in list: ").split(',')))
print(list2)
