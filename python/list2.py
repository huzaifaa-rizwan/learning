# my_list = ["apple", "banana", "cherry"]
# for i in range(len(my_list)):
#     print(my_list[i])

# for item in my_list:
#     print(item)

# for i in range(3):
#     x=input("Enter a fruit name : ")
#     my_list.append(x)
# print(my_list)
# sum=0
# list=[5, 10, 15, 20]
# for value in  list:
#     sum=value+sum
# print(sum)

# mul=1
# list=[2, 3, 4, 5]
# for value in list:
#     mul=value*mul
# print(mul)


list=[5, 10, 25, 20]
lnum=list[0]
for value in  list:
    if value>lnum:
        lnum=value
print(lnum)


list=[30, 8, 5, 10, 25, 20]
snum=list[0]
for value in  list:
    if value < snum:
        snum=value
print(snum)

