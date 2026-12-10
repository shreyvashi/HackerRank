N, M = map(int, input().split())
for i in range(N // 2):
    groups = 2*i + 1
    pattern = ".|" + "..|" * (groups - 1) + "."
    dashes = (M - len(pattern)) // 2
    print("-" * dashes + pattern + "-" * dashes)
print("WELCOME".center(M, "-"))

for i in range((N // 2) - 1, -1 , -1):
    groups = 2*i + 1
    pattern = ".|" + "..|" * (groups - 1) + "."
    dashes = (M - len(pattern)) // 2
    print("-" * dashes + pattern + "-" * dashes)
