name= "nafi"
n1="nus "
print("hello,"+name)
print("hello",n1)
print(name," ",n1)
print(name+" "+n1)

#fstring:

price= 59
text= f"the price is {price} dollars"
print(text)
n2,n3="python","snake"
print(f"i'm {n2} ,see i am not a {n3}")

#index
print(name[3])
#eikhane last index koto number tah jana nah thakle index akare jodi -1 dei tahole last index er value dekha jabe
print(name[-1])

#length
print(len(text))
print(len(n1))

#slicing:
s1=n1[0: -1: 2]
print(s1)
s2=text[0: 23: 4]
print(s2)
s3= "hello"
print(s3[:4:2])
print(s3[0::3])
print(s3[2::])

#reverse:
print(s3[::-1])
print(s3[4:2:-1])

print(s3[1:5]==s3[1:])

#string method:

s4='Cid'
print(s4.upper())
s5= "KID"
print(s5.lower()) 
sent="this is a sentence with a capital letter"
print(sent.capitalize())
