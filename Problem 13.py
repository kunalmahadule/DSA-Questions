# 13. print numbers from 1 to 10 without using loop hint: use Recursion
def printNumber(i):
    print(i)
    # i = i + 1
    if i == 10:
        exit()
    printNumber(i + 1)

i = 1
printNumber(i)