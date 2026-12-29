grades = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95, "Eve": 88}

# 1. Calculate Average
total = sum(grades.values())
print(f"Average: {total / len(grades)}")

# 2. Find Highest
highest = 0
for g in grades.values():
    if g > highest:
        highest = g
print(f"Highest score: {highest}")

# 3. Lookup
name = input("Enter name to search: ")
print(grades.get(name, "Student not found."))