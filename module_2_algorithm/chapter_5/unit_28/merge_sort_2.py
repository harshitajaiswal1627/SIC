def mergesort(S,low,high):
    if low<high:
        mid=(low+high)//2
        mergesort(S,low,mid)
        mergesort(S,mid+1,high)
        merge(S,low,mid,high)
def merge(S,low,mid,high):
    R=[]
    i,j=low,mid+1
    while i<=mid and j<=high:
        if S[i]<S[j]:
            R.append(S[i])
            i+=1
        else:
            R.append(S[j])
            j+=1
    if i>mid:
        for k in range(j,high+1):
            R.append(S[k])
    else:
        for k in range(i,mid+1):
            R.append(S[k])
    for k in range(len(R)):
        S[low+k]=R[k]
arr=[27,10,12,20,13,15,22]
mergesort(arr,0,len(arr)-1)
print(arr)