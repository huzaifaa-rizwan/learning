# loop = to iterate on a statement(s) based on some condition or for a prticular number of times
# function = funtions are used for a logic that is called repetivitly or with minor changes

# built-in function
# print()
# len()
# input()
# int()
# float()
# bool()

# print("Please enter a value: ")
# a = int(input())

# print("Please Enter a value: ")
# b = int(input())

# print("Enter a value: ")
# c = int(input())

def my_test_func():
    print("Please enter a value: ")

def my_sum(value1, value2):
    sum = value1+value2
    print(f"Sum of {value1} and {value2} is : {sum}")


def match_count(number_of_teams_per_group, number_of_groups):
    total_matches_per_group = (number_of_teams_per_group * (number_of_teams_per_group - 1)) / 2
    print(f"Total number of matches for {number_of_teams_per_group} teams are {total_matches_per_group}")
    print(f"Total matches for {number_of_groups} groups are {total_matches_per_group*number_of_groups}")

match_count(5, 4)

match_count(5, 8)

match_count(6, 8)

# a=int(input("value1: "))
# b=int(input("value1: "))
# my_sum(a, b)
# my_sum(4, 5)
# my_sum(6, 8)
# my_sum(45, 65)
# my_sum(40, 35)

# my_test_func()
# a = int(input())

# my_test_func()
# b = int(input())

# my_test_func()
# c = int(input())

# 5! = 5+4+3+2+1

# 5 teams = 1 match with each 

# 1 = 2 3 4 5
# 2 = 3 4 5
# 3 = 4 5
# 4 = 5
# 5