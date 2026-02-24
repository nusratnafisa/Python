"""
#    ----------------------------- Loop ---------------------------
#loop e direct element access kora jay
#for loop:

name ="hello"
for x in name:
 print(x)

print("\n")

colors=["blue","green","white","grey","golden"]
for x in colors:
 print(x)

print("\n")

# nested for loop:
color1=["blue","green"," sky blue"]
for x in color1:
 print(x)
 for i in x:
   print(i)

print("\n")

#range: range dile loop sei porjonto kaj korbe
#[range(start;stop;step)]

for x in  range(5):
  print(x)

print("\n")

for x in range(6):
 print(x+1)

print("\n")

for k in range(1,6):
 print(k)

print("\n")

n= int(input("enter number:"))
for i in range( 1,n):
 print(i)  

print("\n")

for num in range(2,11,2):
  print(num)

print("\n")

list3= [1,2,3,4,5]
sum=sum1=sum2=0
for i in list3:
 if i%2 == 0 :
  sum+=i
print(sum)


for i in range(0,4):
  sum1+=list3[i]
print(sum1)

for i in range (len(list3)):
  sum2+=i
print(sum2)

#prblm 1:

list4=list(input("enter word in list which is seperated by space:").split())

if len(list4)==0:
 print("empty")
else:
 longest_length = 0

 longest_word=[]

 for i in  list4:
  if len(i)> longest_length:
   longest_length=len(i)
   longest_word.append(i)

print("longest words are:")
for i in longest_word:
  print(i)
  
#prblm2:
for i in range(1,5):
 for j in range(1,11):
    print(i,'*',j,'=',i*j)
 print('\n')

#------------------------------------------------------- break :---------------------------------------------------------
numbers= [1,2,3,4,5]
for num in numbers:
  if num==3:
    print("found 3, stopped here ")
    break
  print(num)

#prblm4:
students=['nafi','nabi','bivas','ekra','dipu','jubu']
for st in students:
  if("bivas"==st or "ekra"== st):
    print("cr found")
    break
  else:
    print("cr not found")

#prblm5:
stu=input("enter cr name:")
for st in students:
  if st.upper()== stu.upper():
    print(" cr found ")
    break
  print("cr not found")

# prblm 5 in other way:
if stu in students:
  print(stu," is the cr")
"""
#-------------------------------------------------- continue :--------------------------------------------
number1= [1,2,4,5,6,7,8,10]
for i in number1:
  if i == 3:
    continue
    print(i)
#-------------------------------------------------- reverse:-------------------------------------------
for i in range(len(number1),-1,-1):
  print(i)

for i in reversed(number1):
  print(i)

matrix=[[1,2,3],[4,5,6],[7,8,9]]

for i in matrix:
    sum=0
    for j in i:
        sum+=j
    print(sum,'\n')

number2=[]
for i in number1:
   number2.append(i**2)
print(number2)

number3=[]
for i in number2:
   if i%2==0:
      number3.append(i)
print(number3)

#------------------------------------------------------while loop:-------------------------------------------------------------------------
i=0
while(i<6):
   if (i==3):
      continue
   print(i)
   i+=1
   

