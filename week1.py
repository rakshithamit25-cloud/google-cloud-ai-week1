# 1 Even or odd
n = int(input("Number: "))
print("Even" if n % 2 == 0 else "Odd")

# 2 Largest of three
a, b, c = map(int, input("Three numbers: ").split())
print("Largest:", max(a, b, c))

# 3 Grade from marks
m = int(input("Marks: "))
if m >= 90: print("A")
elif m >= 75: print("B")
elif m >= 50: print("C")
else: print("Fail")

# 4 Sum of 1 to N
N = int(input("N: "))
total = 0
for i in range(1, N + 1):
    total += i
print("Sum:", total)

# 5 Multiplication table
k = int(input("Table of: "))
for i in range(1, 11):
    print(k, "x", i, "=", k * i)
