#Write a program in python to swap two variables without using temporary variable.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Swapping
a, b = b, a

print("After swapping:")
print("a =", a)
print("b =", b) 