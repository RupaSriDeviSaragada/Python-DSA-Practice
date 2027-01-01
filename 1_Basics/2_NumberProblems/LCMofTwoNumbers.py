num1,num2=map(int,input("Enter two numbers:").split())
num1,num2=min(num1,num2),max(num1,num2)
product=num1*num2
print(f"LCM of {num1} and {num2} is :",end=" ")
while num1:
    num1,num2=num2%num1,num1
lcm=product//num2
print(lcm)
#LCM*GCD=num1*num2
#Time Complexity = O(log(min(num1,num2)))
#Space Complexity = O(1)