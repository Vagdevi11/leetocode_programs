from collections import Counter
class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        d=dict(Counter(arr))
        mx=0
        for key,value in d.items():
            if value>mx:
                mx=value
                k=key
        return k        

        