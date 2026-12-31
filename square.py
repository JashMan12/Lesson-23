def process_squares(start, end):
    # Create a list of squares for the range
    squares = [n**2 for n in range(start, end + 1)]
    
    even = [s for s in squares if s % 2 == 0]
    odd = [s for s in squares if s % 2 != 0]
    print("Even:", even)
    print("Odd:", odd)
process_squares(1, 10)