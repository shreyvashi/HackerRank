T = int(input())

for i in range(T):
    N = int(input())
    A = set(map(int, input().split()))

    M = int(input())
    B = set(map(int, input().split()))

    print(A.issubset(B))