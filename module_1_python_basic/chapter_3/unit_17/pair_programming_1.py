def mean3(a,b,c):
    return (a+b+c)/3
def max3(a,b,c):
    return max(a,b,c)
def min3(a,b,c):
    return min(a,b,c)
num1,num2,num3=map(int,input('Enter three numbers: ').split())
print(f'The average value of {num1},{num2},{num3} is {mean3(num1,num2,num3)}') 
print(f'The maximum value of {num1},{num2},{num3} is {max3(num1,num2,num3)}') 
print(f'The minimum value of {num1},{num2},{num3} is {min3(num1,num2,num3)}') 