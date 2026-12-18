A = []

for i in range(5):
    n = int(input())
    A.append(n)

print(A[2:5])
B = A.copy()
B.reverse()
print(B[0:3])
print(B)