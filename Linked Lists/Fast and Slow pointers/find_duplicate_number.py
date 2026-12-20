def findDuplicate(nums):
    for num in nums:
        i= abs(num)-1
        if nums[i]<0:
            return i+1
        else:
            nums[i]= -1* abs(nums[i])

        #using a set
        """
        numset= set()
        for num in nums:
            if num in numset:
                return num
            else:
                numset.add(num)
        """
        #can also be solved by sorting