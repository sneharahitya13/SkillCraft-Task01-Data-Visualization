n = int(input("Enter the number to be checked"))
for i in range(2,n):
    if(n%i==0):
        print(" the number is prime")
        break
    else:
        print(" the number is not a prime number")
        break
if n<=1:
    print(" the number is not a prime number")
    