class Solution:
    def replaceDigits(self, s: str) -> str:
        l=list(s)
        k=""
        for i in range(0,len(l)):
            if l[i].isdigit():
                x=chr(ord(l[i-1])+int(l[i]))
                k=k+x 
            else:

                k=k+l[i]    
        return k 
        



        