class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        currCost=0
        maxLength=0
        n,i,j=len(s),0,0
        while j<n :
            while i<=j and currCost >maxCost :
                currCost-= abs(ord(s[i])-ord(t[i]))
                i+=1
            currCost+=abs(ord(s[j])-ord(t[j]))
            if currCost <= maxCost :
                maxLength = max(maxLength,j-i+1)
            j+=1
        return maxLength