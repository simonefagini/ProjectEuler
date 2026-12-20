#https://projecteuler.net/problem=2

fibonacci = [1,2]
maxLimit = 4000000


while (fibonacci[-2]+fibonacci[-1]) <= maxLimit:
	fibonacci.append(fibonacci[-2]+fibonacci[-1])

fibEven = []

for k in fibonacci:
	if k % 2 == 0:
		fibEven.append(k)

print(sum(fibEven))