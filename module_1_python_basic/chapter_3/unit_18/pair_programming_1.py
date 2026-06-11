def factorial(k):
    if k==0 or k==1:
        return 1
    return k*factorial(k-1)
def euler(n):
    if n==0:
        return 1
    return euler(n-1)+1/factorial(n)
value=euler(20)
print(f'{value:.5f}')