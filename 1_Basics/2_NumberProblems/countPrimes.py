import math
number=int(input("Enter a number:"))
prime=[True]*(number+1)
prime[0]=prime[1]=False
for i in range(2,int(math.sqrt(number))+1,1):
    if prime[i]:
        for j in range(i*i,number+1,i):
            prime[j]=False
print("The prime numbers in given range : ")
count=0
for i in range(number+1):
    if prime[i]:
        count+=1
        print(i," ")
print(f"The number of primes from 1 to {number} are {count}")
#Time Complexity = O(nloglog(n))
#Space Complexity = O(n)

