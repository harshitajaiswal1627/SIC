def search_insert_position(nums,x):
    low,high=0,len(nums)-1
    while(low<=high):
        mid=(low+high)//2
        if x>=nums[mid-1] and x<=nums[mid+1]:
            return mid
        elif x>nums[mid]:
            low=mid+1
        else:
            high=mid-1
nums=[10,20,40,50,60,80]
x=int(input("Enter a number to be inserted: "))
pos=search_insert_position(nums,x)
print(f"{x} should be inserted at position {pos}.")
nums.insert(pos,x)
print(nums)