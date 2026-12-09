class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        i,j=0,0
        n,m=len(s),len(spaces)
        L=[]
        for space in spaces:
            L.append(s[j:space])
            j=space
        L.append(s[j:])
        return " ".join(L)
