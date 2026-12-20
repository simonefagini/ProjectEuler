#Registration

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

print(sum(oddSquare))		




