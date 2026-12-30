std=[55, 45, 35, 65, 55]
print(std)
print(std[1])
print("Number of students", len(std))
std[1] = 25
print(std)
std.insert(2, 40)
print(std)
# std.pop()
# print(std)
# std.pop()
# print(std)
del(std[2])
print(std)
std.remove(55)
print(std)
std_name=["Huz", "Has", "Had"]
print(std_name)
std_name.insert(2, "Maria")
print(std_name)
std_name.append("Rizwan")
print(std_name)
print(len(std_name))
std_name.remove("Has")
print(std_name)


mix_list=["Hashir", 1, 2, True, "Huzaifa"]
print(mix_list)
mix_list.insert(2, 10)
mix_list.append("Hadia")
print(len(mix_list))
print(mix_list)
mix_list.append("Huzaifa")
print(mix_list)
mix_list.remove("Huzaifa")
del(mix_list[2])
mix_list.pop()
print(mix_list)
# 6, 2, 3, 4, 5, 1
lst = [1, 2]
# del lst
print(lst)

my_list = [1, 'a', ["list", 64, [0, 1], False]]
print(my_list[2][2][1]) 