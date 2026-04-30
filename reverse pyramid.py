n = int(input("Enter number of rows: "))

for i in range(n, 0, -1):
    for j in range(n,n-1,-1):
        print(j, end=" ")
    print()
