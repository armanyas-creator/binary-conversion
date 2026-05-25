decimal_num = int(input("Enter a number: "))
binary_num = ""

temp = decimal_num

if temp == 0:
    binary_num = "0"
else:
    while temp > 0:
        remainder = temp % 2
        binary_num = str(remainder) + binary_num
        temp = temp // 2
print(f"The binary representation of {decimal_num} is: {binary_num}")
