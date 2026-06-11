def bubblesort(S):
    n=len(S)
    count=0
    for i in range(n):
        print(S)
        for j in range(n-1):
            if S[j]>S[j+1]:
                count+=1
                S[j],S[j+1]=S[j+1],S[j]
    print(f"total swaps: {count}")
arr=[50,30,40,20,10]
print(f"list before sortong: {arr}")
bubblesort(arr)
print(f"list after sorting: {arr}")