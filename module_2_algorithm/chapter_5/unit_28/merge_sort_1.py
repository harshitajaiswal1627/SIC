def mergesort(S):
    n=len(S)
    if n>1:
        print(S)
        mid=n//2
        L,R=S[:mid],S[mid:]
        mergesort(L)
        mergesort(R)
        merge(S,L,R)
def merge(S,L,R):
    index=0
    while len(L)>0 and len(R)>0:
        if L[0]<=R[0]:
            S[index]=L.pop(0)
        else:
            S[index]=R.pop(0)
        index+=1
    while len(L)!=0:
        S[index]=L.pop(0)
        index+=1
    while len(R)!=0:
        S[index]=R.pop(0)
        index+=1
arr=[27,10,12,20,25,13,15,22]
mergesort(arr)
print(arr)