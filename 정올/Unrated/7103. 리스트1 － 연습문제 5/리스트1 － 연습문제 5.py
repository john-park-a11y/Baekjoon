A = []
B = []

for i in range(5):
    na = int(input())
    A.append(na)

for j in range(3):
    nb = int(input())
    B.append(nb)

print(list(reversed(A)))
print(A+B)
print(A)
