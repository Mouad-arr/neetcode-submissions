class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        n,m=len(s),len(t)
        i,j=n-1,m-1
        while i>=0 or j>=0:
            if i>=0 and j>=0 and s[i]==t[j] and s[i]!='#':
                i-=1
                j-=1
            elif i>=0 and j>=0 and s[i] == '#' and t[j]=='#':
                c1,c2=0,0
                while i>=0 and s[i]=='#':
                    i-=1
                    c1+=1
                i-=c1
                while j>=0 and t[j]=='#':
                    j-=1
                    c2+=1
                j-=c2
            elif i>=0 and s[i]=='#':
                c1=0
                while i>=0 and s[i]=='#':
                    i-=1
                    c1+=1
                i-=c1
            elif j>=0 and t[j]=='#':
                c2=0
                while j>=0 and t[j]=='#':
                    j-=1
                    c2+=1
                j-=c2
            else:
                return False
        return i<=0 and j<=0