from functools import reduce
numbers=list(range(1,101))
sum=reduce(lambda x,y:x+y,numbers)
print(f'Sum of {numbers[0]} to {numbers[len(numbers)-1]} : {sum}')