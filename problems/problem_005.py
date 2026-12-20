# https://projecteuler.net/problem=5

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

print(smallest)