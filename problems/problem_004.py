#https://projecteuler.net/problem=4

# A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is 9009 = 91 x 99.
# Find the largest palindrome made from the product of two 3-digit numbers.

# Improvement: no list needed. Keep a running maximum instead:
#   best = 0
#   ...
#   if test > best and isPalindrome(test):
#       best = test
# This saves memory, and the cheap "test > best" check runs first,
# so the palindrome check is skipped for products that can't win.
def isPalindrome(number):

	number = str(number)

	# Improvement: range(len(number) // 2) is enough.
	# Each step compares a character with its mirror (number[w] vs number[-w-1]).
	# After the halfway point, the same pairs get compared again from the other
	# side (w=3 repeats w=2, w=4 repeats w=1, ...), so the second half is wasted work.
	# For odd lengths, the middle character is skipped, which is fine because it
	# always matches itself.
	# Simplest alternative: return number == number[::-1]
	for w in range(0,len(number)):
		if number[w] != number[-w-1]:
			return False

	return True

def largest_palindrome_product():

	palindromes = []

	# j starts at i because i*j == j*i, so checking both orders is redundant.
	for i in range(100,1000):
		for j in range(i,1000):
			test = i*j
			if isPalindrome(test):
				palindromes.append(test)

	return max(palindromes)

print(largest_palindrome_product())
