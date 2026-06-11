def binary_search(nums,x,low,high):
    if low>high:
        return -1
    mid=(low+high)//2
    if nums[mid]==x:
        return mid
    elif nums[mid]>x:
        return binary_search(nums,x,low,mid-1)
    else:
        return binary_search(nums,x,mid+1,high)
nums=[5,10,15,23,35,46,78,89,92]
x=int(input("Enter a number to search: "))
pos=binary_search(nums,x,0,len(nums)-1)
if pos==-1:
    print(f"{x} not found")
else:
    print(f"{x} found at {pos} index")