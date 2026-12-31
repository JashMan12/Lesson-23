rows = 5
for i in range(1, rows + 1):
    # Spaces decrease as i increases
    spaces = " " * (rows - i)
    stars = "*" * i
    print(spaces + stars)