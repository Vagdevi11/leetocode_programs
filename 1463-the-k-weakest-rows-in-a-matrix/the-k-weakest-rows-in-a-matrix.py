class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        d={}
        l=[]
        count=0
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                if mat[i][j]==1:
                    count+=1
            l.append(count)
            count=0
        for i in range(len(l)):
            d[i]=l[i]
        p=dict(sorted(d.items(),key=lambda item:item[1]))
        ans=[]
        for i in p.keys():

            if k!=0:
                ans.append(i)
                k-=1
        return ans        



