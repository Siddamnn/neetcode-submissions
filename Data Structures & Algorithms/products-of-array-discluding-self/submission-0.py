class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero=0
        prod=1
        res=[]
        #two zero condition
        for i in nums:
            if i==0:
                zero+=1
            if zero==2:
                return ([0 for _ in range(len(nums))])
        #one zero condition
        if zero==1:
            res=[0 for _ in range(len(nums))]
            for i in nums:
                if i==0:
                    continue
                else:
                    prod*=i
            res[nums.index(0)]=prod
            return res
        #no zeroes
        for i in range(len(nums)):
            prod*=nums[i]
        for i in range(len(nums)):
            res.append(prod//nums[i])
        return res