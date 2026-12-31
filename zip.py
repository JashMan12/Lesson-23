chicken=[1,2]
fish=["Apple","Bob"]
Boy=list(zip(chicken,fish))
print(Boy)

for x,y in zip(chicken,fish[::-1]):
    print(x,y)

low=[9,2,1,6]
high=["hi","hello","Hola","Goodmoring"]
Mydict={low:high for low,high in zip(low,high)}
print(Mydictdef process_squares(start, end):
    # Create a list of squares for the range
    squares = [n**2 for n in range(start, end + 1)]
    
    # Now create your odd and even lists from 'squares'
    # Hint: use 'if s % 2 == 0' for evens
    
    print("Evens:", evens)
    print("Odds:", odds)

# Call your function here)