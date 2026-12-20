#https://projecteuler.net/problem=1

upperLimit = 1000
multiples = []

for i in range(1,upperLimit):
	if i % 3 == 0 or i % 5 == 0:
		multiples.append(i)

totalSum = sum(multiples)
print(totalSum)