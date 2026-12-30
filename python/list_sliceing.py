list1 = [2,7,3,9,2,4,1]
# list2 = list1
list2 = list1[:]
# list1.append(5)
# list1.insert(0, 10)
# print(list2)
# print(list1)
list1.sort(reverse=True)
sorted(list1, reverse=True)
list2 = list1[:]
list3=list1[2:]
list4=list1[2:4]
list5=list1[:4]
list6=list1[1:-1]
list7=list1[:-6]
list8=list1[-1:2]
print("List 1 : ", list1)
print("List 2 : ", list2)
print("List 3 : ", list3)
print("List 4 : ", list4)
print("List 5 : ", list5)
print("List 6 : ", list6)
print("List 7 : ", list7)
print("List 8 : ", list8)

top3=list1[:4]

bottom3=list1[1:5]
del bottom3[1:2]
print("Bottom 3 : ", bottom3)
del bottom3[:]
print("Bottom 3 : ", bottom3)
del bottom3
# print("Bottom 3 : ", bottom3)

print(7 in list1)
# print(7 not in list1)

# for i in list1:
#     if i == 7:
#         print("True")
#         break
# else:
#     print("False")

# names = ["Huzaifa", "Hashir", "HADIA", "Rizwan"]
# print ("hadia" in names)

my_list = [15, 3, 11, 5, 1, 9, 7, 17, 13]
largest = my_list[0]


# for i in range(1, len(my_list)):
#     if my_list[i] > largest:
#         largest = my_list[i]

print(largest)

for i in my_list[1:]:
    if i > largest:
        largest = i


to_find=7
for i in range(len(my_list)):
    if my_list[i] == to_find:
        print("True")
        break

for i in my_list:
    if i == to_find:
        print("True")
        break