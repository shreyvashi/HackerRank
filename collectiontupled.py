from collections import namedtuple
N = int(input())
Student = namedtuple('Student', input().split())
print(f"{sum(int(Student(*input().split()).MARKS) for _ in range(N)) / N:.2f}")