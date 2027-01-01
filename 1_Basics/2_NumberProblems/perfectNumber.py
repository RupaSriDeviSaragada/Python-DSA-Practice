number=int(input("Enter a number:"))
sum=0
if number<=0:
    print(f"{number} is not a Perfect number")
    exit()
for i in range(1,number//2+1):
    if number%i==0:
        sum+=i
if sum==number:
    print(f"{number} is a Perfect Number")
else:
    print(f"{number} is not a Perfect Number")
#Time Complexity = O(n)
#Space Complexity = O(1)