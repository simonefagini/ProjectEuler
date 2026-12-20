#https://projecteuler.net/problem=3

n = 600851475143
factors = []
i = 2

while i * i <= n:
    while n % i == 0:
        factors.append(i)
        n //= i
    i += 1
if n > 1:
    factors.append(n)

print(factors[-1])