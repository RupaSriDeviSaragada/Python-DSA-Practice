import math
number=int(input("Enter a number:"))
sum=0
if number<=0:
    print(f"{number} is not a perfect number")
else:
    for i in range(1,int(math.sqrt(number))+1):
        if number%i==0:
            sum+=i
            if i!=number//i:
                sum+=number//i
    sum-=number
    if sum==number:
        print(f"{number} is a perfect number")
    else:
        print(f"{number} is not a perfect number")
#Time Complexity = O(sqrt(n))
#Space Commplexity = O(1)
