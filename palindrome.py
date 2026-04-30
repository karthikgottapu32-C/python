def is_palindrome(n):
    rev = 0
    temp = n
    
    while temp > 0:
        r = temp % 10
        rev = rev * 10 + r
        temp //= 10
        
    return rev == n


n = int(input("Enter a number: "))

if is_palindrome(n):
    print("It is a palindrome")
else:
    print("It is ! a palindrome")
