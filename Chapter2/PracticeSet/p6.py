# Write a python program to calculate the square of a number entered by the user.

number=int(input("Enter a number: "))
print("Square of a number: ", number * number)
print("Square of a number: ", number ** 2)
print("Square of a number: ", number ^ 2) # wrong output because ^ not used for power in python, it is used for bitwise XOR operation.

