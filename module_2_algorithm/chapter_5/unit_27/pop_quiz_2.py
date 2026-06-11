def insertionsort(S):
    n=len(S)
    count=0
    for i in range(1,n):
        print(S)
        x=S[i]
        j=i-1
        while j>=0:
            count+=1
            if S[j]>x:
                S[j+1]=S[j]
                j-=1
            else: break
        S[j+1]=x
    print(f"total comparisons: {count}")
arr=[50,30,40,10,20]
print(f"list before sorting: {arr}")
insertionsort(arr)
print(f"list after sorting: {arr}")