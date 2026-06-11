def sum_num(n):
    if n==0:
        return 0
    return n+sum_num(n-1)
num=int(input('Enter the number: '))
print('The sum from 1 to {} is: {}'.format(num,sum_num(num)))