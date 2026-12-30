# x=int(input("Enter a value : "))

# if x > 0:
#     print("positive")
# elif x < 0:
#     print("negative")
# else:
#     print("zero")

# x=int(input("Enter a value : "))
# psum=0
# nsum=0

# while x != 0:
#     if x < 0:
#         print(f"{x} + {nsum} is : ", x + nsum)
#         nsum = x + nsum
#     if x > 0:
#         print(f"{x} + {psum} is : ", x + psum)
#         psum = x + psum
#     x=int(input("Enter a value : "))
# print("Sum of positive values : ", psum)
# print("Sum of negative values : ", nsum)
counter=0
marks=1
asum=0
bsum=0
csum=0
fsum=0
while marks != 0:
    marks=int(input("Enter marks : "))
    if marks < 0 or marks > 100:
        print("Invalid marks")
    elif marks >= 90:
        print("A grade")
        asum = marks + asum
        counter += 100
    elif marks >= 80:
        print("B grade")
        bsum = marks + bsum
        counter += 100
    elif marks >= 70:
        print("C grade")
        csum = marks + csum
        counter += 100
    else:
        print("Fail")
        fsum = marks + fsum
        counter += 100
print("Sum of A grades are : ", asum)
print("Sum of B grades are : ", bsum)
print("Sum of C grades are : ", csum)
print("Sum of F grades are : ", fsum)
print("Counter : ", counter)
print("Average is : ", (asum + bsum + csum + fsum) / counter * 100)
