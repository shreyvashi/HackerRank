import cmath

z = complex(input())
r = abs(z)

result = cmath.phase(z)
print(r)
print(result)