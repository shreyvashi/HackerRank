# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import combinations

S , k = input().split()
k = int(k)
for i in range(1 , k + 1):
    result = combinations(sorted(S), i)

    for item in result:
        print("".join(item))
