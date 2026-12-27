class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        d={}
        ans=[]
        for i in nums:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=1
        for k,v in d.items():
            if v>(len(nums)/3):
                ans.append(k)
        return ans                    
              
        