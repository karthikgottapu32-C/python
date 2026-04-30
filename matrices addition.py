r1=int(input("enter number of rows FOR A:"))
c1=int(input("enter number of columns  for a:"))
r2=int(input("enter number of row for b:"))
c2=int(input("enter number of columns for b:"))
a=[]
b=[]
for i in range(r1):
    row=[]
    for j in range(c1):
        x=int(input("enter element of matrix a at position (%d,%d):"%(i,j)))
        row.append(x)
    a.append(row)
for i in range(r2):
    row=[]
    for j in range(c2):
        x=int(input("enter element of matrxi b at position (%d,%d):"%(i,j)))
        row.append(x)
    b.append(row)
result=[]
if(r1==r2 and c1==c2):
    for i in range(r1):
        row=[]
        for j in range(c1):
            sum=a[i][j]+b[i][j]
            row.append(sum)
        result.append(row)
     
    print("the sum of the two matrices is :")
    for i in range(r1):
        for j in range(c1):
            print(result[i][j],end=" ")
        print()
else:
    print("matrix addition is not possible")
