class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        target=[]
        for i in range(len(index)):
            target.insert(index[i],nums[i])
            print(target)
        return target    
        