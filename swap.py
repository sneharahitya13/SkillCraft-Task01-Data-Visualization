#swapping of two numbers
#method 1
a = int(input("enter the first value"))
b = int(input("enter the second value"))
t=a
a=b
b=t
print(" the numbers after swapping",a,b)
#method 2
a = a^b
b = a^b
a = a^b
print("the numbers after swapping",a,b)
#method 3
a = a+b
b = a-b
a = a-b
print("the numbers after swapping",a,b)
#method 4
a,b=b,a
print("the numbers after swapping",a,b)
