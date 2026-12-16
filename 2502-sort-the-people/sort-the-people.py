class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        x=heights
        ans=[]
        k=sorted(heights,reverse=True)
        for i in k:
            m=x.index(i)
            ans.append(names[m])
        return ans    
