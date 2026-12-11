class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        dire=deque()
        radiant=deque()
        for i in range(len(senate)):
            if senate[i]=="R":
                radiant.append(i)
            else:
                dire.append(i)
        while radiant and dire:
            if dire[0]>radiant[0]:
                dire.popleft()
                radiant.append(radiant.popleft()+len(senate))        
            else:
                radiant.popleft()
                dire.append(dire.popleft()+len(senate))
        return "Radiant" if radiant else "Dire"        