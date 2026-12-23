# https://projecteuler.net/problem=10

# The sum of the primes below 10 is 2 + 3 + 5 + 7 = 17.
# Find the sum of all the primes below two million.

import math

def isPrime(p):

	# Primes start at 2, so this rejects 0, 1 and all negatives
	if p < 2:
		return False

	if p == 2:
		return True

	# Excetion for 2, then exclude the even
	if p % 2 == 0:
		return False
	
	# Divisors come in pairs (36 = 4 * 9), so stop at the square root
	for k in range(3,math.isqrt(p) + 1,2): 
		if p % k == 0:
			return False
	return True


def primeSum(cap):

	primes = []

	for p in range(2,cap):
		
		if isPrime(p):
			primes.append(p)

	return sum(primes)

print(primeSum(2000000))