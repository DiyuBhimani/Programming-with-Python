# Write a program which will allow user to enter 10 numbers and display largest odd number from them. It will display appropriate message in case if no odd number is found. 

largest = None

for i in range(10):
    n = int(input("Enter number: "))
    
    if n % 2 != 0:  # check odd
        if largest is None or n > largest:
            largest = n

if largest is None:
    print("No odd number found")
else:
    print("Largest odd number is:", largest)