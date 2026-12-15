class Solution:
    def pivotInteger(self, n: int) -> int:
        if n==1:
            return 1
        else:
            k=1
            while k<n:
                if sum(range(1,k+1))==sum(range(k,n+1)):
                    return k
                k+=1
            return -1         
        