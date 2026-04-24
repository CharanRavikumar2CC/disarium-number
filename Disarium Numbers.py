num = int(input("Enter a number: "))

num_str = str(num)

total = 0

i = 0
while i < len(num_str):
    digit = int(num_str[i])
    total = total + digit ** (i + 1)
    i = i + 1

if total == num:
    print(num, "is a Disarium number")
else:
    print(num, "is NOT a Disarium number")