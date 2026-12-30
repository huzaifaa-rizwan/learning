option = int(input("Enter value 1 to 5 : "))

while option != 5:
    number1=int(input("Enter Value 1 : "))
    number2=int(input("Enter Value 2 : "))

    if option == 1:
        print(f"Sum of {number1} and {number2} is :", number1 + number2)
    
    if option == 2:
        print(f"Subtraction of {number1} and {number2} is :", number1 - number2)

    if option == 3:
        print(f"Multiplication of {number1} and {number2} is :", number1 * number2)

    elif option == 4:
        if option == 0:
            print("Division with 0 is not supported")

        else :
            print(f"Division of {number1} and {number2} is :", number1 / number2)
    option = int(input("Enter value 1 to 5 : "))
print("Outside the loop")
