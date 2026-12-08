class Solution:
    def reverseWords(self, s: str) -> str:
        res=""
        cur=""
        i,n=0,len(s)
        while i<n :
            cur=""
            while i<n and s[i]!=" ":
                cur+=s[i]
                i+=1
            res+=cur[::-1]
            i+=1
            if i<n :
                res+=" "
        return res