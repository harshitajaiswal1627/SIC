def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Recursive calls
        merge_sort(left_half)
        merge_sort(right_half)

        # Merge step
        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        # Copy remaining elements
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


# Main program
n = int(input("Enter number of employees: "))
salaries = []

print("Enter employee salaries:")
for _ in range(n):
    salaries.append(int(input()))

print("\nOriginal Salaries:")
print(" ".join(map(str, salaries)))

merge_sort(salaries)

print("\nSorted Salaries:")
for s in salaries:
    print(s)

lowest = salaries[0]
highest = salaries[-1]
salary_range = highest - lowest

print(f"\nLowest Salary : {lowest}")
print(f"Highest Salary: {highest}")
print(f"\nSalary Range : {salary_range}")