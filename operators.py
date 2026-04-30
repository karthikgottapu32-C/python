Python 3.13.12 (tags/v3.13.12:1cbe481, Feb  3 2026, 18:22:25) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=6
b=7
print("addition is :",a+b)
addition is : 13
print("subtraction is :",a-b)
subtraction is : -1
print("division is :"b/a)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("division is :",b/a)
division is : 1.1666666666666667
print("floor division is :",b//a)
floor division is : 1
print("exponent is :",a**b)
exponent is : 279936
print(a<b)
True
print(a>b)
False
print(a<=b)
True
print(a>=b)
False
print(a=b)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    print(a=b)
TypeError: print() got an unexpected keyword argument 'a'
print(a==b)
False
print(a!=b)
True



























a=50
b=70
a==b
False
a+=b
print(a)
120
a-=b
print(a)
50
>>> a*=b
>>> print(a)
3500
>>> a/=b
>>> print(a)
50.0
>>> a=True
>>> b=False
>>> print(a and b)
False
>>> print(a or b)
True
>>> print(not b)
True
>>> a=25
>>> b=5
>>> print(a&b)
1
>>> print(a|b)
29
>>> print(a^b)
28
>>> print(~a)
-26
>>> print(a>>b)
0
>>> print(a<<b)
800
print("hello world")
hello world
a=160
b=20
c=6
a=[1,2,3,4]
b=[2,3,4,5]
print(1 in a)
True
print(1 in b)
False
print(6 not in a)
True
print(4 not in a)
False
print(10 in a)
False
a=20
b=26
c=a
print(a is c)
True
print(b is c)
False
print(a+b)
46
print("multiplication is :"a*b)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
