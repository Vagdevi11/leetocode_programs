from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q=deque()
        x=len(tickets)
        for i in range(x):
            q.append(i)
        # another method
        # q=deque(range(len(tickets)))
        t=0
        while tickets[k]>0 :
            tickets[q[0]]-=1
            t+=1
            p=q.popleft()
            if tickets[p]>0:
                q.append(p)
        return t        
