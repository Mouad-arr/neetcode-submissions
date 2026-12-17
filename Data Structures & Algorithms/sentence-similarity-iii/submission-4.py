class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        sentence1 = sentence1.split()
        sentence2 = sentence2.split()
        n,m=len(sentence1),len(sentence2)
        if m>n :
            sentence1,sentence2=sentence2,sentence1
            n,m=m,n
        i,j=0,0
        enough=False
        while i<n and j<m:
            if sentence1[i]==sentence2[j]:
                i+=1
                j+=1
            elif enough:
                return False
            else:
                i=n-m+j
                if sentence1[i]!=sentence2[j] :
                    return False
                j+=1
                i+=1
                enough=True
        return (i==n and j==m ) or not enough
        