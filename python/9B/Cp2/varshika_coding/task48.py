r = int(input("Enter the number of rows the triangle should be: "))
for row in range(1, r + 1):
    for col in range(row):
        print("*",end=" ")
    print()
