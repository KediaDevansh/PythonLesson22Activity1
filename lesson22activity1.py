number = int(input("Enter A Number"))
digits = len(str(number))
result = 0
temp = number
while temp>0:
    digit = temp%10
    result+= digit**digits
    temp//=10
if result==number:
    print(number," is an armstrong number.")
else:
    print(number," is not an armstrong number.")