def bin_search(nums,x):
    low,high=0,len(nums)-1
    while low<=high:
        mid=(low+high)//2
        if nums[mid]==x:
            return mid
        elif(nums[mid]>x):
            high=mid-1
        else: low=mid+1
    return -1
nums=[1,2,3,4,5,6,7,8,9,10]
print('Given list of numbers: ',nums)
x=int(input('Enter a number to search: '))
pos=bin_search(nums,x)
if(pos!=-1):
    print(f"{x} is found in the list at {bin_search(nums,x)}")
else:
    print(f"{x} is not found in the list.")    