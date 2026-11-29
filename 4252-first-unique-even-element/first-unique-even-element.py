class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        if len(nums)==1:
            if nums[0]%2==0:
                return nums[0]
            else:
                return -1
        else:            

            for i in range(len(nums)):
                if nums[i]%2==0 and nums.count(nums[i])==1:
                    return nums[i]
            return -1        