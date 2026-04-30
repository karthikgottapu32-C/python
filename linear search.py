list=[]
n=int(input("enter size of the list:"))
for i in range(n):
    x=int(input("enter element %d:"%i))
    list.append(x)
key=int(input("enter key elemnt:"))
count=0
for i in range(n):
    if(list[i]==key):
        print("element found at index %d"%i)
        break
else:
    print("element not found")

    