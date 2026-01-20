# Taking range input from the user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

# List to store square values
squares = []

# Creating list of square values
for i in range(start, end + 1):
    squares.append(i * i)

# Lists for even and odd squares
even_squares = []
odd_squares = []

# Separating even and odd square values
for num in squares:
    if num % 2 == 0:
        even_squares.append(num)
    else:
        odd_squares.append(num)

# Displaying results
print("Square values:", squares)
print("Even square values:", even_squares)
print("Odd square values:", odd_squares)
