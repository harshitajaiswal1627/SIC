print('1. Addition 2. Subtraction 3. Multiplication 4. Division')
op=int(input('Enter the operation you want to perform:'))
num1=int(input('Enter the first number: '))
num2=int(input('Enter the second number: '))
if op==1:
    print(num1,'+',num2,'=',num1+num2)
elif op==2:
    print(num1,'-',num2,'=',num1-num2)
elif op==3:
    print(num1,'*',num2,'=',num1*num2)
elif op==4:
    if num2!=0:
        print(num1,'/',num2,'=',num1/num2)
    else:
        print('Division by zero is not allowed.')
else:
    print('Entered an incorrect operation.')