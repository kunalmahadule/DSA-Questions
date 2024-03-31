
# 10.Reverse the array without using inbuild function
# 1
arr = [22,3,2,53,21]
print("Default array is ",arr)
print("Array after reversing is ",arr[::-1])

# 2
arr = [22, 3, 2, 53, 21]
res = []
print("Default array is ",arr)
count=len(arr)-1
for i in range(len(arr)):
    res.append(arr[count])
    count -= 1

print("Array after reversing is ", res)


# 3
arr = [22, 3, 2, 53, 21]
n=len(arr)
print("Default array is ",arr)
for j in range(0, int(n/2)):
    temp = arr[j]
    arr[j] = arr[n-1-j]
    arr[n-1-j] = temp
print("Array after reversing is ", arr)
