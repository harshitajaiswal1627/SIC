def cel2fah(cel):
    return cel*9/5+32
for i in range(10,51,10):
    print(f'{i} degrees Celsius = {cel2fah(i)} degrees Fahrenheit')
print(cel2fah(37))