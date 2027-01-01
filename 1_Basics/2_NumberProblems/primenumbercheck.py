import math
number=int(input("Enter a number:"))
def prime(n):
    if n==0 or n==1:
        return False
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return False
    return True
if prime(number):
    print(f"{number} is a Prime number")
else:
    print(f"{number} is not a Prime number")
#Time Complexity = O(sqrt(n))
#Space Complexity = O(1)