#list and array pry same but array teh data type dewa lage mane same type er data rakha lage but 
list1=[]#empty list
list2=[1,2,3,4,5]
print(list2)
print(list2[3])

#list slicing:
print(list2[1:4])

#length
print(len(list2))

#modifing element
list2[3]=6
print(list2)

#index:
a= list2.index(6)
print(a)

#concatenation
#duita indivisual list eksathe concate korbo 
list3=[7,8,9,10,11]
list1= list2 + list3
print(list1)

#repetition
# same list er element repeat kore new list toiri korbo
list4=[13,14,15]
rep_list = list4 * 2
print(rep_list)

#sort
list1.sort()
print(list1)

#count
print(rep_list.count(13))

#reverse
list3.reverse()
print(list3)

#clearing
list1.clear()
print(list1)

#append : jodi kono value add korte chai list e tokhon append use kori , jodi eksathe onk gula value add korte chai tokhon append use korle list akare add hobe 
list2.append(4)
list2.append([8,9])
print(list2)

#remove
list2.remove([8,9])
print(list2)
list2.remove(4)

#extend : jodi onk gula value add korte chai tokhon extend use kori
list2.extend([8,9])
print(list2)

#insert: jodi nirdisto kono index e value add korte chai tokhon
list2.insert(3,4)
print(list2)
#pop:
p=list2.pop()
print(list2)

#copy
list5=list2.copy()
print(list5)

#input:------------------------------------------------------------------------
# eikhane input string akare jache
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

#-------------------------------------------loop for list:-------------------------------------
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