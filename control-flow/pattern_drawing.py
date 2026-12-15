size = int(input("Enter the size of the pattern: "))

i = 1

while i <= size:
    j = 1
    while j <= size:
        print("*", end="")
        j = j + 1
    i = i + 1
    print()
    