def subArrayRanges(nums):
        n= len(nums)
        prev_smaller=[-1]*n
        next_smaller=[n]*n
        stack=[]
        #for minimum
        for i in range(n-1,-1,-1):  #next smaller
            while stack and nums[stack[-1]]>nums[i]:
                stack.pop()
            if stack:
                next_smaller[i]=stack[-1]
            stack.append(i)
        stack=[]
        for i in range(n):          #previous smaller
            while stack and nums[stack[-1]]>=nums[i]:
                stack.pop()
            if stack:
                prev_smaller[i]=stack[-1]
            stack.append(i)
        minimum=0
        for i in range(n):
            left= i-prev_smaller[i]
            right=next_smaller[i]-i
            minimum= minimum+ (nums[i]*left*right)

        #for maximum
        prev_greater=[-1]*n
        next_greater=[n]*n
        stack=[]
        #next greater
        for i in range(n-1,-1,-1):
            while stack and nums[stack[-1]]<=nums[i]:
                stack.pop()
            if stack:
                next_greater[i]=stack[-1]
            stack.append(i)
        #previous greater
        stack=[]
        for i in range(n):
            while stack and nums[stack[-1]]<nums[i]:
                stack.pop()
            if stack:
                prev_greater[i]=stack[-1]
            stack.append(i)
        maximum=0
        for i in range(n):
            left=i-prev_greater[i]
            right=next_greater[i]-i
            maximum= maximum+ (nums[i]*left*right)
        return maximum-minimum

print(subArrayRanges([4,-2,-3,4,1]))