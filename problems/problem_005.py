# https://projecteuler.net/problem=5

# 2520 is the smallest number that can be divided by each of the numbers from 1 to 10 without any remainder.
# What is the smallest positive number that is evenly divisible (divisible with no remainder) by all of the numbers from 1 to 20?

# Efficient solution: the answer is lcm(1, 2, ..., num_limit).
# lcm(a, b) = a * b // gcd(a, b), with gcd computed by Euclid's algorithm.
# Folds the lcm across 1..num_limit, one number at a time: O(n log n) total.
# n = 20 runs instantly; n = 1000 does too.
#
# Least common multiple (lcm / mcm):
#   https://en.wikipedia.org/wiki/Least_common_multiple
#   https://it.wikipedia.org/wiki/Minimo_comune_multiplo
# Greatest common divisor (gcd / MCD) and Euclid's algorithm:
#   https://en.wikipedia.org/wiki/Greatest_common_divisor
#   https://en.wikipedia.org/wiki/Euclidean_algorithm
#   https://it.wikipedia.org/wiki/Algoritmo_di_Euclide

def smallest_multiple():

    num_limit = 20
    smallest = 1

    for i in range(1, num_limit + 1):

        # gcd(smallest, i) with Euclid's algorithm
        a = smallest
        b = i
        while b != 0:
            a, b = b, a % b
        gcd = a

        # lcm(smallest, i)
        smallest = smallest * i // gcd

    return smallest

print(smallest_multiple())
