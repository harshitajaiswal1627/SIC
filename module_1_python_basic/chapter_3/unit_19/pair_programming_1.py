scores = [100, 90, 95, 90, 80, 70, 0, 80, 90, 90, 0, 90, 100, 75, 20, 30, 50, 90]

# Step 1: Split scores into groups of 3

students = [scores[i:i+3] for i in range(0, len(scores), 3)]

# Step 2: Count total students
total_students = len(students)

# Step 3: Filter students with no zero scores
valid_students = [s for s in students if all(score != 0 for score in s)]
valid_count = len(valid_students)

# Step 4: Print results
print(f'scores = {scores}')
print(f'The number of total students is {total_students}.')
print(f'The number of students with valid scores is {valid_count}.')
print(valid_students)
