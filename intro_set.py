def average(array):
    # your code goes here
    unique_heights = set(array)
    
    sum_of_height = sum(unique_heights)
    
    total_height = len(unique_heights)
    
    Avg = sum_of_height / total_height
    
    return round(Avg,3)
if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)