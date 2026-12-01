class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        single=0
        db=0
        for i in range(len(nums)):
            if len(str(nums[i]))==1:
                single+=nums[i]
            else:
                db+=nums[i]  
        return single!=db          
        