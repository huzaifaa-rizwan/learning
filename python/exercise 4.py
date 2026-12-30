# for i in range (5, 16):
#     # i=i+1
#     print(f"{i}")

# x=int(input("Enter a value : "))
# for y in range (1, 11):
#     print(f"{x} X {y} :" , x * y)

# bal=1000
# whitdraw=int(input("Enter an amount : "))
# while whitdraw != 0:
#     if whitdraw == 0:
#         break
#     elif whitdraw > bal:
#         print("Not enough balance")
#     elif whitdraw < 0:
#         print("Not a valid amount")
#     else:
#         bal = bal - whitdraw 
#         print(f"Remaining balance = {bal} ")
#     whitdraw=int(input("Enter an amount : "))













bal=1000
whitdraw=int(input("Enter an amount : "))
while whitdraw != 0:
    if whitdraw > bal:
        print("Not enough balance")
    elif whitdraw < 0:
        print("Not a valid amount")
    # elif whitdraw == 0:
    #     break
    else:
        bal = bal - whitdraw
        print(f"Remaining amount is = {bal}")
    whitdraw=int(input("Enter an amount : "))
print("Thank u for banking with us")

# password="Huzaifa"
# for j in range(3):
#     userpass=input("Enter password : ")
#     if userpass == password:
#         print("Succesfully logged in")
#         break
#     else:
#         if j == 2:
#             print("Your account has been locked")
#             break
#         print("Try again")











password="Huzaifa"
for j in range(3):
    userpass=input("Enter a password : ")
    if password == userpass:
        print("Succecfully logged in")
        break
    else:
        if j == 2:
            print("Your account has been locked")
            break
        print("Try again")
