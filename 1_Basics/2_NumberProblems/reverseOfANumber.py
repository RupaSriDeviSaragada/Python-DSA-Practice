number=int(input("Enter a number:"))
reverse=digit=0
while number>0:
    digit=number%10
    reverse=reverse*10+digit
    number//=10
print(f"Reverse of a given number is {reverse}")

