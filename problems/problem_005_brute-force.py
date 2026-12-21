# https://projecteuler.net/problem=5

# 2520 is the smallest number that can be divided by each of the numbers from 1 to 10 without any remainder.
# What is the smallest positive number that is evenly divisible (divisible with no remainder) by all of the numbers from 1 to 20?

# Brute force that actually finishes.
# Same check as the naive version, but scans upward from num_limit
# and stops at the first valid k, which is the smallest by definition.
# Still slow in Python (tens of seconds to a few minutes), but it finishes.

import math

def smallest_multiple():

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

    return smallest

print(smallest_multiple())
