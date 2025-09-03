# Take input of rows from user
r = int(input("Enter the amount of rows: "))
for i in range(r):
    for j in range(i):
       slice = " " * (r-1) + "*" * i
    print(slice)