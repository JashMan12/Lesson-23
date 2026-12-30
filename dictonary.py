grades = {"Adrain": 67, "Ryan": 85, "Nathan": 54, "Aidan": 45, "Jaden": 100}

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