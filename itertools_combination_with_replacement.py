# Enter your code here. Read input from STDIN. Print output to STDOUT

from itertools import combinations_with_replacement

s , k = input().split()
k = int(k)

result = combinations_with_replacement(sorted(s), k)
for item in result:
    print("".join(item))
    