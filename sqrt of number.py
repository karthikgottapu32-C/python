import math
n=int(input("enter a number:"))

root=math.isqrt(n)

if root*root==n:
    
    print("\nPERFECT SQUARE")
    
else:
    
    print("\nNOT A PERFECT SQUARE")
