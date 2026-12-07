class Solution:
    def isPalindrome(self,s):
        n=len(s)
        i,j=0,n-1
        while i<j :
            if s[i]==s[j]:
                i+=1
                j-=1
            else:
                return False
        return True
    def shortestPalindrome(self, s: str) -> str:
        n=len(s)
        if n<=1 :
            return s
        res=""
        i=n-1
        while not self.isPalindrome(res+s) and i>=0:
            res+=s[i]
            i-=1
        return res+s