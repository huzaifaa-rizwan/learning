count=1
i=int(input("Enter a value : "))
while count <= 10:
    print(f"{i} x {count} = ", count * i)
    count += 1
print("")

table=int(input("Value : "))
for i in range (1 , 11):
    print(f"{table} x {i} = ", i * table)
print("")

sum=0
for x in range (1, 11):
    print(f"{sum} + {x} = ", sum + x)
    sum += x
print("")
    
fac=1
for y in range(1, 6):
    fac = fac * y
    # print(f"{y} x {fac} = ", y * fac)
print(fac)    

