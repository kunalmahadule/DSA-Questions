# 9.Swap two numbers without using 3rd number
# approach 1
x = 10
y = 5
print("Before Swapping: x = ", x, " y =", y)
# Code to swap 'x' and 'y'
x = x ^ y;  # x now becomes 15 (1111)
y = x ^ y;  # y becomes 10 (1010)
x = x ^ y;  # x becomes 5 (0101)
print("After Swapping: x = ", x, " y =", y)

# approach 2
x = 10
y = 5
# Code to swap 'x' and 'y'
# x now becomes 15
x = x + y
# y becomes 10
y = x - y

# x becomes 5
x = x - y
print("After Swapping: x =", x, " y =", y)

# approach 3
x = 10
y = 5
print("Before Swapping: x = ", x, " y =", y)
# Code to swap 'x' and 'y'
x = x * y;  # x now becomes 15 (1111)
y = x // y;  # y becomes 10 (1010)
x = x // y;  # x becomes 5 (0101)
print("After Swapping: x = ", x, " y =", y)