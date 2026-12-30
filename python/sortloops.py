list = [4, 7, 9, 2, 1]
list = [1, 4, 7, 1, 9, 2]
list = [1, 2, 1, 3, 7, 1]
# counter=0
# for j in range(len(list)):
#     for i in range(len(list) - 1):
#         counter += 1
#         if list[i] < list[i + 1]:
#             list[i], list[i + 1] = list[i + 1], list[i]
#     print(list)
# print(counter)

counter=0
my_list = list
swapped = True
# num = int(input("How many elements do you want to sort: "))
# for i in range(num):
#     val = float(input("Enter a list element: "))
#     my_list.append(val)

print(my_list)

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        counter += 1
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]
print(my_list)
print(counter)

# var1 = 10
# var2 = 20
# temp = 0
# temp = var1
# var1 = var2
# var2 = temp
# var1, var2 = var2, temp
# print(var1, var2)
