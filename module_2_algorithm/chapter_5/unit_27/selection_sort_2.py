def selectionsort(S):
    R=[]
    while len(S)>0:
        print(R,S)
        smallest=S.index(min(S))
        R.append(S[smallest])
        S.pop(smallest)
    return R
arr=[50,30,40,10,20]
print(f"list before sorting: {arr}")
new_arr=selectionsort(arr)
print(f"list after sorting: {new_arr}")