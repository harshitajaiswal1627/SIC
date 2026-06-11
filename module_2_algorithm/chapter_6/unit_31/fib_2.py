F={0:0,1:1}
def fib(n):
    if n in F:
        return F[n]
    else:
        F[n]=fib(n-1)+fib(n-2)
        return F[n]
n=int(input("Enter a number: "))
print(fib(n))