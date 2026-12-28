class Solution:
    def isFascinating(self, n: int) -> bool:
        numbers=['1','2','3','4','5','6','7','8','9']
        s=str(n)
        n1=str(2*n)
        n2=str(3*n)
        ans=(s+n1+n2)
        l=list(ans)
        l.sort()
        return l==numbers
        