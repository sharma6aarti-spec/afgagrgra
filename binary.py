def oddoccuring(arr):
    res=0
    for element in arr:
        res=res^element

    return res
arr = []
n = int(input("Enter array size: "))
while (n):
    number = int(input("Enter number: "))
    arr.append(number)
    n-=1
print("odd occuring number is: ", oddoccuring(arr))

