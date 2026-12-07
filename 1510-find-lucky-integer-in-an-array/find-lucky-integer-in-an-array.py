class Solution:
    def findLucky(self, arr: list[int]) -> int:
        d={}
        for i in arr:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=1
        ans=[]
        for k,v in d.items():
            if k==v:
                ans.append(v)
        if ans!=[]:
            return max(ans)
        return -1                   

