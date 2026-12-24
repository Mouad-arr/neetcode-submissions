class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        n=len(s)
        count=0
        a,b,c=0,0,0
        k=0
        i,j=0,0
        while i<n :
            if s[i]=='a':
                a+=1
            elif s[i]=='b':
                b+=1
            elif s[i]=='c':
                c+=1
            if a>0 and b>0 and c>0 :
                k=0
                while j<=i and a>0 and b>0 and c>0:
                    if s[j]=='a':
                        a-=1
                        k+=n-i
                    elif s[j]=='b':
                        b-=1
                        k+=n-i
                    elif s[j]=='c':
                        c-=1
                        k+=n-i
                    j+=1
                count+=k
            i+=1
        return count