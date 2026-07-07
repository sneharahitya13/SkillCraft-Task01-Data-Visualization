def max1(arr,n):
    max=arr[0]
    for i in range(1,n):
       
        if arr[i]>max:
             
            max = arr[i]
        return max
print("Enter the array elements")
arr = list(map(int,input(" ").split()))
n = len(arr)
result = max1(arr,n)
print(" the maximum value is",result)


    