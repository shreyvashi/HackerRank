N = int(input())
English =  set(map(int, input().split()))

M = int(input())
French =  set(map(int, input().split()))

print(len(English.symmetric_difference(French)))