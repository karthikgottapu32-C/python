tuple=("kartheek","manohar","rohit","pavan","sampath","kumar","kartheek")
print(tuple)
print(tuple[4])
print(tuple[-3])
print(tuple[:5])
print(tuple[3:5])
print(type(tuple))
dict={}
print(dict)
dict[0]="name"
print(dict)
# Matrix addition

A = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

B = [[9, 8, 7],
     [6, 5, 4],
     [3, 2, 1]]

result = [[0,0,0],
          [0,0,0],
          [0,0,0]]

for i in range(len(A)):
    for j in range(len(A[0])):
        result[i][j] = A[i][j] + B[i][j]

print("Result Matrix:")
for row in result:
    print(row)

