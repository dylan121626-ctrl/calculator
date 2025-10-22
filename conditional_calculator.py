# num = input("Type a number.\n ")
# num = int(num)
# if num % 2 ==0:
#     print(f"{num} is an even number.")
# elif num % 5 == 0:
#     print(f"{num} is divisible by 5.")
#     print(f"{num} is an odd number.")
# print("Done.")

num1 = input("please enter first number without any commas.\n")
op = input("please type operator\n"
           "for addition enter: +\n"
           "for subtraction enter: -\n"
           "for multiplication enter: *\n"
           "for division enter: /\n")
num2 = input("please enter second number without any commas.\n")

num1 = int(num1)
num2 = int(num2)

if op == "+":

    print(f"{num1} + {num2} = {num1 + num2}")
elif op == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
elif op == "*":
    print(f"{num1} * {num2} = {num1 * num2}")
elif op == "/":
    print(f"{num1} / {num2} = {num1 / num2}")
else:
    print("This function is not supported.")
print("Thank you for using my calculator.")

"""
Filename: simple_calculator.py
Author: <Mayemba, Dylan>
Created: <09/04/2025>
Instructor: Holtslander
"""
