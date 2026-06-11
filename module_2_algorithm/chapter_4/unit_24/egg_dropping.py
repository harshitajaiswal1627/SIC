def find_highest_floor(height,breaking):
    for i in range(1,height+1):
        if i>=breaking:
            return i-1
    return height
from random import randint
height=int(input("Enter the height of the building: "))
breaking=randint(1,height)
floor=find_highest_floor(height,breaking)
if floor==1:
    print(f"your egg will be safe till {floor}st floor")
elif floor==2:
    print(f"Your egg will be safe till {floor}nd floor")
elif floor==3:
    print(f"Your egg will be safe till {floor}rd floor")
else:
    print(f"Your egg will be safe till {floor}-th floor")