num=int(input('Enter a number: '))
num=str(num)
i,j=0,len(num)-1
bool=True
while(i<j):
    if num[i]!=num[j]:
        print(num,' is not a palindrome.')
        bool=False
        break
    i+=1
    j-=1
if bool:
    print(num,' is a palindrome.')