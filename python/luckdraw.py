list_of_lucky_draw = [45, 67, 89, 100, 101, 110, 120, 150, 200]
my_list = [67, 87, 120, 140, 170]
won_list=[]

for i in my_list:
    if i in list_of_lucky_draw:
        won_list.append(i)
        # print(i)

print(won_list)