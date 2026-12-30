a=1
while a !=0:
    a=int(input("Enter a number : "))
    if a == 0:
        break
    elif a % 5 == 0 and a % 2 == 0:
        print("It is even and divisible by 5")
    else:
        print("Not valid")
    