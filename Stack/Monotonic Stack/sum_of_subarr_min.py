def sumSubarrayMins(nums):
    n= len(nums)
    prev=[-1]*n
    next=[n]*n
    stack=[]
    for i in range(n-1,-1,-1):
        while stack and nums[stack[-1]]>nums[i]:
            stack.pop()
        if stack:
            next[i]=stack[-1]
        stack.append(i)
    stack=[]
    for i in range(n):
        while stack and nums[stack[-1]]>=nums[i]:
            stack.pop()
        if stack:
            prev[i]=stack[-1]
        stack.append(i)
    summ=0
    for i in range(n):
        left= i-prev[i]
        right=next[i]-i
        summ= summ+ (nums[i]*left*right)
    return summ % ((10**9)+7)

print(sumSubarrayMins([11,81,94,43,3]))