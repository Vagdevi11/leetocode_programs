class Solution:
    def sumZero(self, n: int) -> list[int]:
        l=[]
        if n%2!=0:
            l.append(0)
        i=1    
        while len(l)<n:
            l.append(i)
            l.append(-i)
            i+=1
        return l    
                
