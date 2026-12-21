#Registration

# (Reconstructed from the code; the original statement isn't saved anywhere.)
# For each of the 403000 numbers in the testing group, from 1 to 403000, take the square.
# Find the sum of the squares that are odd.

def registration_odd_squares():

	testingGroup = 403000
	squares = []
	oddSquare = []
	g = 1

	while g < testingGroup+1:

		squares.append(g*g)
		g += 1

	for i in squares:
		if i % 2 != 0:
			oddSquare.append(i)

	return sum(oddSquare)

print(registration_odd_squares())
