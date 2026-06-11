def bubblesort(S):
    n=len(S)
    for i in range(n):
        print(S)
        for j in range(n-1):
            if S[j]>S[j+1]:
                S[j],S[j+1]=S[j+1],S[j]
arr=[50,30,40,10,20]
print(f"list before sortong: {arr}")
bubblesort(arr)
print(f"list after sorting: {arr}")