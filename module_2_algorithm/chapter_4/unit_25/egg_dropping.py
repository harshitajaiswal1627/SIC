def find_highest_safe_floor(height,breaking):
    low,high=1,height
    while low<high:
        mid=(high+low)//2
        if mid>=breaking:
            high=mid
        else:
            low=mid+1
    return low-1
height=int(input("Enter the number of floors: "))
breaking=int(input("Input the first breaking floor: "))
floor=find_highest_safe_floor(height,breaking)
if floor==1:
    print(f"your egg will be safe till {floor}st floor")
elif floor==2:
    print(f"Your egg will be safe till {floor}nd floor")
elif floor==3:
    print(f"Your egg will be safe till {floor}rd floor")
else:
    print(f"Your egg will be safe till {floor}-th floor")