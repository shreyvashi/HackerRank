N = int(input())
english = set(map(int, input().split()))

M = int(input())
french = set(map(int, input().split()))

print(len(english.union(french)))