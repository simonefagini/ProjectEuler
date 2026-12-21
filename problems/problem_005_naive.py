# https://projecteuler.net/problem=5

# 2520 is the smallest number that can be divided by each of the numbers from 1 to 10 without any remainder.
# What is the smallest positive number that is evenly divisible (divisible with no remainder) by all of the numbers from 1 to 20?

# Intentionally naive brute force, kept to demonstrate poor scaling.
# Scans every k from n! down to 1 and keeps the last valid one,
# so it always does ~n! iterations: O(n! * n) worst case.
# DISCLAIMER: num_limit is lowered to 10 on purpose (answer 2520, runs instantly).
# With the real problem's n = 20 it would take thousands of years and never finish.

import math

def smallest_multiple():

    num_limit = 10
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

    return smallest

print(smallest_multiple())
