# even or odd using two methods
n = int(input("Enter the value to be checked"))
if n%2==0:
    print("the number is even")
else:
    print("the number is odd")
# method 2
if(n&1):
    print("the number is odd" )
else:
    print("the number is even")
