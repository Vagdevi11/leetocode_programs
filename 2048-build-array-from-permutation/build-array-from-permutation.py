class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        m=[]
        for i in range(len(nums)):
            m.append(nums[nums[i]])
        return m 