def maximum_subarray(arr):
    n=len(arr)
    dp=[0]*n
    dp[0]=arr[0]
    max_sum=arr[0]
    for i in range(1,n):
        dp[i]=max(arr[i],arr[i]+dp[i-1])
        max_sum=max(max_sum,dp[i])
    return max_sum
arr=[-2,1,-3,4,-1,2,1,-5,4]
m=maximum_subarray(arr)
print(m)