list=[]
n=int(input("enter number of elements:"))
for  i in range (n):
    x=int(input("enter element %d"%i))
    list.insert(i,x)
for i in range(n):
    print(list[i])
print("even numbers in the list is :")
for i in range (n):
    if list[i]%2==0:
        print(list[i])5