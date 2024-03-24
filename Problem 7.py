
# 7.Take two array form user of same size then make addition of two arrays and  store result in the third array
# with removing duplicates and asending order
n = int(input("Enter the size of the array:  "))
print()
arr1 = []
arr2 = []
result = []
for i in range(n):
    a = int(input(f"Enter the {i}th element of arr1:  "))
    arr1.append(a)
print()
for i in range(n):
    b = int(input(f"Enter the {i}th element of arr2:  "))
    arr2.append(b)

arr1.sort()
arr2.sort()
print("arr1 = ", arr1)
print("arr2 = ", arr2)

print("After removing duplicates and asending order array is: ")
for i in range(n):
    c = arr1[i] + arr2[i]
    result.append(c)

ab = list(set(result))
ab.sort()
print("result = ",ab)
