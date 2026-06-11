def find_two(nums):
    x=y=0
    count=0
    for i in range(1,len(nums)):
        count+=1
        if nums[x]<nums[i]:
            x=i
        elif nums[y]>nums[i]:
            count+=1
            y=i
    print("total number of comparisons done: ",count)
    return x,y
nums=[11,37,45,26,59,28,17,53]
i,j=find_two(nums)
print(nums[i],nums[j])