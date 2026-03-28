#Write a program in python to find out maximum and minimum number out of three user entered number. 

# Take three numbers as input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

# Find maximum and minimum
maximum = max(num1, num2, num3)
minimum = min(num1, num2, num3)

# Display the results
print("Maximum number is:", maximum)
print("Minimum number is:", minimum)