mylist = [(1,2), (4,5), (4,2), (3,1), (9,4)]

# Split first, then convert each to int
num1, num2 = map(int, input('Enter two integers: ').split())

new_tup = (num1, num2)
found = True

# Check if exact tuple exists
for i in range(len(mylist)):
    if mylist[i] == new_tup:
        print(f'There is an element {new_tup} at index {i} of the list.')
        found = False
        break

# Check reversed tuple
rev_tup = new_tup[::-1]
for i in range(len(mylist)):
    if mylist[i] == rev_tup:
        print(f'There is no element {new_tup}, but {rev_tup} is there at index {i} of the list.')
        found = False
        break

# If neither found
if found:
    print('There is no such element.')
