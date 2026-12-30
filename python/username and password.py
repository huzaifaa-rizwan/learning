username="huzaifa"
password="Menu"

for i in range(3):
    u=input("Enter username : ")
    p=input("Enter the password : ")
    if password == p and username == u:
        print("Login successful")
        break
    elif p != password and u != username:
        print("Invalid username or password")
else:
    print("Account locked")





# p=int(input("Enter a number : "))
# while p != 0:
#     if p > 10 and p < 50:
#         print("It lies between 10-50") 
#     elif p < 10 or p > 50:
#         print("It does not lie between 10-50")
#     elif p == 0:
#         break
#     p=int(input("Enter a number : "))



    # rlight="red" 
    # glight="green"
    # ylight="yellow"
    # q=input("Enter a color : ")
    # if q == rlight:
    #     print("Stop")
    # elif q == glight:
    #     print("You can go")
    # elif q == ylight:
    #     print("Get ready")
    # else:
    #     print("Invalid color")


