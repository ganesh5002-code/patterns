# take input of user
r = int(input("Enter the amount of rows"))
for i in range(r):
    for j in range(i+1):
        print("*", end=" ")
    print()