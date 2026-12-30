# x=int(input("Enter value 1 : "))
# y=int(input("Enter value 2 : "))
# z=int(input("Enter value 3 : "))

# print(f"sum of {x}, {y} and {z} = ", x+y+z)

# if x > y and x > z:
#     print(f"{x} is greater")
# elif y > x and y > z:
#     print(f"{y} is greater")
# elif z > x and z > y:
#     print(f"{z} is greater")


# if x < y and x < z:
#     print(f"{x} is smaller")
# elif y < x and y < z:
#     print(f"{y} is smaller")
# elif z < x and z < y:
#     print(f"{z} is smaller")

# sig=input("Enter red, yellow, green : ")
# if sig== "red":
#     print("Chaln kate ga")

# elif sig== "yellow":
#     print("Get ready")

# elif sig== "green":
#     print("Go")
# else:
#     print("Wrong signal")
# even=0
# odd=0

# u=int(input("Enter a number : "))
# for i in range (1, u):
#     num = input("enter a number")
#     if i % 2==0:
#         even=even+i
#         # print("even")
#     else:
#         odd=odd+i
#         # print("odd")
# print(f"Sum of even =  {even}")
# print(f"Sum of odd =  {odd}")

even=0
odd=0
num=1

while num != 0:
    num = int(input("Enter a number or 0 to exit : "))
    if num % 2 == 0:
        even = even + num
        # print("even")
    else:
        odd = odd + num
        # print("odd")
print(f"Sum of even = {even}")
print(f"Sum of odd = {odd}")