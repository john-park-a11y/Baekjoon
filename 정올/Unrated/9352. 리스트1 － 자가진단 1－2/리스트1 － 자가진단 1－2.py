num = []

for i in range(50):
    n = int(input())
    num.append(n)

for i in range(49, -1, -1):
    print(num[i], end = " ")