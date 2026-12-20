# https://projecteuler.net/problem=5

# Brute force that actually finishes.
# Same check as the naive version, but scans upward from num_limit
# and stops at the first valid k, which is the smallest by definition.
# Still slow in Python (tens of seconds to a few minutes), but it finishes.

import math

num_limit = 20
upper_bound = math.factorial(num_limit)
smallest = 1
b = False

for k in range(num_limit, upper_bound + 1):
    for i in range(num_limit, 1, -1):

        if k % i != 0:
            b = False
            break
        b = True

    if b:
        smallest = k
        break

print(smallest)