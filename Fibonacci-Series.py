n = int(input("Enter the number: "))
a = 0
b = 1

for i in range(n):
    print(f"{a}\t", end="")
    c = a + b
    a = b
    b = c
