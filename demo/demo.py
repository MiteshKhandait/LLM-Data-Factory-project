for i in range(6):
    print(i*"*")

for j in range(6):
    for k in range(5-(j+1)):
        print("*", end="")
    print()