
price=80

while True:
    age=int(input("Enter Your age : "))
    if age < 12:
        print("50 percent discount : ", price * 50/100)
        print("Ticket price : ", price - (price * 50/100))
    elif age > 12 and age < 60:
        print("Full price")
    elif age > 60:
        print("30 percent discount", price * 30 / 100)
        print("Ticket price", price - (price * 30 / 100))
    