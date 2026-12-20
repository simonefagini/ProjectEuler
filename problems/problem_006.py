#https://projecteuler.net/problem=6


n = 100

def sum_first_n(n):
	return n*(n+1)//2

def sum_squares_n(n):
	return n*(n+1)*(2*n+1)//6


diff = (sum_first_n(n)**2) - sum_squares_n(n)
print(diff)
