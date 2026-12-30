# for i in reversed(range(10)):
#     for j in range(i):
#         print(i, end="")
#     print("")
# swap=True
list = [3, 8, 9, 2,  5, 1, 15, 11]
# while swap:
#     swap=False
#     for i in range(len(list) - 1):
#         if list[i] < list[i + 1]:
#             swap=True
#             list[i], list[i + 1] = list[i + 1], list[i]
#             print(list)
#     print(list)
# print(list)
list = [3, 8, 9, 2,  5, 1, 15, 11]
# num=0
# oddnum=0
# smallnum=list[0]
# bignum=list[0]
# for i in range(len(list)):
#     # if list[i] % 2 == 0:
#     #     num=num + list[i]
#     # else:
#     #     oddnum=oddnum + list[i]

#     if bignum < list[i]:
#         bignum=list[i]
#     if smallnum > list[i]:
#         smallnum=list[i]
# print(bignum)    
# print(smallnum)    


list = [3, 8, 9, 2,  5, 1, 15, 11]
list1=[]
list2=[]
for i in range(len(list)):
    if list[i] % 2 == 0:
        list1.append(list[i])
    else:
        list2.append(list[i])
print(list)
print(list1)
print(list2)