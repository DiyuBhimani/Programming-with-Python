#Write a Python Program to Convert Decimal to Binary, Octal and Hexadecimal 

# Input from user
num = int(input("Enter a decimal number: "))

# Conversions
binary = bin(num)
octal = oct(num)
hexadecimal = hex(num)

# Output
print("Binary:", binary)
print("Octal:", octal)
print("Hexadecimal:", hexadecimal)