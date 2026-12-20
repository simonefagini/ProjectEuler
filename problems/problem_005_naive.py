# https://projecteuler.net/problem=5

# Intentionally naive brute force, kept to demonstrate poor scaling.
# Scans every k from n! down to 1 and keeps the last valid one,
# so it always does ~n! iterations: O(n! * n) worst case.
# n = 10 runs instantly; n = 20 would take thousands of years and never finish.

import math

num_limit = 20
upper_bound = math.factorial(num_limit) #basically the product of all the divisors.
smallest = 1
b = False

for k in range(upper_bound, 0, -1):
    for i in range(num_limit, 1, -1):

        if k % i != 0:
            b = False
            break
        b = True

    if b:
        smallest = k

print(smallest)