# https://projecteuler.net/problem=11

# In the 20x20 grid below, four numbers along a diagonal line have been marked in red.
# [grid_011.txt]
# The product of these numbers is 26x63x78x14 = 1788696.
# What is the greatest product of four adjacent numbers in the same direction (up, down, left, right, or diagonally) in the 20x20 grid?

grid = []

with open("grid_011.txt") as f:
    for line in f:
        row = []
        for number in line.split():   
            row.append(int(number))   
        grid.append(row)

def nth_adjacent_grid_numbers(n):

	largest = 0

	for i in range(20):
		for j in range(20):

			prod_H = 1
			prod_V = 1
			prod_D = 1
			prod_A = 1

			for k in range(n):

				if j + n <= 20:
					prod_H *= grid[i][j+k]
				if i + n <= 20:
					prod_V *= grid[i+k][j]
				if i + n <= 20 and j + n <= 20:
					prod_D *= grid[i+k][j+k]
				if i + n <= 20 and j - n >= -1:
					prod_A *= grid[i+k][j-k]


			largest = max(largest, prod_H, prod_V, prod_D, prod_A)
			

	return largest

print(nth_adjacent_grid_numbers(4))