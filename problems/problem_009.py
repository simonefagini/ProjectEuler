# https://projecteuler.net/problem=9

# A Pythagorean triplet is a set of three natural numbers, a < b < c, for which, a^2 + b^2 = c^2.
# For example, 3^2 + 4^2 = 9 + 16 = 25 = 5^2
# There exists exactly one Pythagorean triplet for which a + b + c = 1000
#Find the product a*b*c.


def pythagorean_triplet(tSum):

	for a in range(1,tSum//3):
		for b in range(a+1,(tSum-a)//2+1):

			c = tSum-a-b

			if a*a + b*b == c*c:
				return a*b*c
	return None

print(pythagorean_triplet(1000))