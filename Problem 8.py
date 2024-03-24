
# 8.Find the common element between two arrays of integers
Array1 = [1, 2, 5, 5, 8, 9, 7, 10]
Array2 = [1, 0, 6, 15, 6, 4, 7, 0]

for x in Array1:
    for y in Array2:
        if x == y:
            print(f"Common element is : {x}")