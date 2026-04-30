a={1,3,2}
b={2,3,4,5}
print("the intersection is using &",a&b)
a={2,9,8,7}
b={4,5,6,7}
print("THE DIFFERENCE IS :",a-b)
print("THE DIFFERENCE IS :",b-a)
print("THE DIFFERENCE IS :",a^b)
firstset={"EAST","WEST","NORTH"}
firstset.add("SOUTH")
print(firstset)
firstset.remove("EAST")
firstset.pop()
print(firstset)
print(len(firstset))
firstset.clear()
print(firstset)
c={"EAST","WEST"}
d={"NORTH","SOUTH"}
c.update(d)
print(c)
k={"EAST","WEST"}
k=k.union({"NORTH","SOUTH"})
print(k)
k.discard("EAST")
print(k)
s=c.copy()
print(s)

