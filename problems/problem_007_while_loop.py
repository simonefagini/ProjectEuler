#https://projecteuler.net/problem=7

#By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, we can see that the $6$th prime is 13.
#What is the 10'001st prime number?

import math

def isPrime(p):

	# Primes start at 2, so this rejects 0, 1 and all negatives.
	if p < 2:
		return False

	if p == 2:
		return True

	# Excetion for 2, then exclude the even
	if p % 2 == 0:
		return False
	
	# Divisors come in pairs (36 = 4 * 9), so stop at the square root.
	for k in range(3,math.isqrt(p) + 1,2): 
		if p % k == 0:
			return False
	return True

def nth_prime_number(n):

	if n == 1:
		return 2

	primes_found = 1
	test_num = 1

	while primes_found < n:

		test_num = test_num+2

		if isPrime(test_num):
			primes_found +=1

	return test_num

print(nth_prime_number(10001))