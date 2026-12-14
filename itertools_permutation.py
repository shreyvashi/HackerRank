# Enter your code here. Read input from STDIN. Print output to STDOUT

from itertools import permutations

S , k = input().split()
k = int(k)

result = permutations(sorted(S), k)

for item in result:
    print("".join(item))