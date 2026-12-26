A = set(map(int , input().split()))
N = int(input())

result = True

for i in range(N):
    B = set(map(int , input().split()))
    
    if A>B:
        pass
    
    else:
        result = False
        
print(result)