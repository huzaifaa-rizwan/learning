option = int(input("Enter 1 to 5: "))

while option != 5:

    number1 = int(input("Enter first number : "))
    number2 = int(input("Enter second number : "))

    if option == 1:
        print(f"Sum of {number1} and {number2} is : ", number1 + number2)

    elif option == 2:
        print(f"Difference of {number1} and {number2} is : ", number1 - number2)

    elif option == 3:
        print(f"Product of {number1} and {number2} is : ", number1 * number2)

    elif option == 4:
        if number2 == 0:
            print("Division by zero is not allowed")
        else:
            print(f"Division of {number1} and {number2} is : ", number1 / number2)

    print ("Press 1 for addition")
    print ("Press 2 for subtract")
    print ("Press 3 for multiplication")
    print ("Press 4 for division")
    print ("Press 5 for exit")
    option = int(input("Enter 1 to 5: "))

print ("Outside the loop")
