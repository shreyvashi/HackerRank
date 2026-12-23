# Enter your code here. Read input from STDIN. Print output to STDOUT
N =int(input())
A = set(map(int, input().split()))
M = int(input())

for i in range(M):
     
    operation = input().split()
    
    other_set = set(map(int , input().split()))
    
    if operation[0] == 'intersection_update':
        A.intersection_update(other_set)
        
    elif operation[0] == 'update':
        A.update(other_set)
        
    elif operation[0] == 'symmetric_difference_update':
        A.symmetric_difference_update(other_set)
        
    elif operation[0] == 'difference_update':
        A.difference_update(other_set)
        
    else:
        print("Invalid")
        
print(sum(A))