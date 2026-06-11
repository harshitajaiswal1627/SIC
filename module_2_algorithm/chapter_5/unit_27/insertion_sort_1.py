def insertionsort(S):
    R=[]
    while len(S)>0:
        print(R,S)
        x=S.pop(0)
        j=len(R)-1
        while j>=0 and R[j]>x:
            j-=1
        R.insert(j+1,x)
    return R
arr=[50,30,40,10,20]
print(f"list before sortong: {arr}")
new_arr=insertionsort(arr)
print(f"list after sorting: {new_arr}")