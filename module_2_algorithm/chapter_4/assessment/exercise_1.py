def book_binary_search(book_id,id):
    comp=0
    low,high=0,len(book_id)-1
    while(low<=high):
        comp+=1
        mid=(low+high)//2
        if id==book_id[mid]:
            dic={'position':mid,'comparison':comp}
            return dic
        elif id>book_id[mid]:
            low=mid+1
        else:
            high=mid-1
    return {'position':-1,'comparison':comp}
book_id=list(range(101,121))
id=int(input('Enter Book ID:'))
dic=book_binary_search(book_id,id)
if dic['position']==-1:
    print("Book not Found")
    print(f"Comparisons:{dic['comparison']}")
else:
    print("Book Found")
    print(f"Position:{dic['position']}")
    print(f"Comparisons:{dic['comparison']}")