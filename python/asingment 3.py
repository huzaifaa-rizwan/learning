rlight="red" 
glight="green"
ylight="yellow"
q=input("Enter a color : ")
if q == rlight:
    print("Stop")
elif q == glight:
    print("You can go")
elif q == ylight:
    print("Get ready")
else:
    print("Invalid color")