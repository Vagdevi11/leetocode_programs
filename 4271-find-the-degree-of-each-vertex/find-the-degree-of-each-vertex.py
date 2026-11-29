class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        x=[]
        count=0
        for l in matrix:
            for i in l:
                if i==1:
                    count+=1
            x.append(count)
            count=0
        return x    


        