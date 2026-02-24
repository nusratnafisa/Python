
#if codition:
x=int(input("enter number:"))
if x>5:
 print(x)

#if /elif/else condition:
if x<0:
 print(x," is less than 0")
elif x>0 :
 print(x," is greater than 0")
else:
   print(x, " is equal zero")

#if/else condition:
y= int(input("enter another number:"))
if (y%2==0) :
 print( y , " is an even number ")
else:
 print(y ," is a odd number")
 
#nested if/ else:
  
if x<0:
  print(x," is less than 0")
  if (x%2==0) :
   print( x , " is an even number ")
  else:
   print(x ," is a odd number")
elif x>0 :
  print(x," is greater than 0")
  if (x%2==0) :
   print( x , " is an even number ")
  else:
   print(x ," is a odd number")
else:
   print(x, " is equal zero")

