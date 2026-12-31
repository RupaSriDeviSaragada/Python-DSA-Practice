number=int(input("Enter a number:"))
largest=float('-inf')
while number>0:
    digit=number%10
    number//=10
    largest=max(largest,digit)
print(f"The Largest digit in given number is {largest}")