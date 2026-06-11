def selectionsort(S):
    n=len(S)
    for i in range(n-1):
        print(S)
        for j in range(i+1,n):
            if S[i]>S[j]:
                S[i],S[j]=S[j],S[i]
arr=[50,30,40,10,20]
print(f"list before sorting: {arr}")
selectionsort(arr)
print(f"list after sorting: {arr}")