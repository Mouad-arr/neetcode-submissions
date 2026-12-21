class Solution:
    def minFlips(self, s: str) -> int:
        n=len(s)
        if n==1:
            return 0
        s=s+s
        target=""
        for i in range(2*n):
            if i%2==0:
                target+="0"
            else:
                target+="1"
        diff=0
        for i in range(n):
            if s[i]!=target[i]:
                diff+=1
        minResult=min(diff,n-diff)
        i=n
        while i<2*n:
            if s[i-n]!=target[n-i]:
                diff-=1
            if s[i]!=target[i]:
                diff+=1
            minResult=min(minResult,min(diff,n-diff))
            i+=1
        return minResult