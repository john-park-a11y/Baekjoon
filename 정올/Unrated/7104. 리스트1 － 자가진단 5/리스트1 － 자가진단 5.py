A = []
B = []
C = []

for i in range(5):
    n = int(input())
    A.append(n)

B = A[::-1]
C = B[:]
cv = int(input())
C.append(cv)

print("A =", A)
print("B =", B)
print("C =", C)