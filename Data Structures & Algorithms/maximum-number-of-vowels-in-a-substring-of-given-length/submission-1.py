class Solution:
    def maxVowels(self, s: str, k: int) -> int:   
        vowels={'a','e','i','o','u'}
        longest=0
        n=len(s)
        for i in range(k):
            if s[i] in vowels:
                longest+=1
        i=k
        cur=longest
        while i<n :
            if s[i-k] in vowels:
                cur-=1
            if s[i] in vowels:
                cur+=1
                longest=max(longest,cur)
            i+=1
        return longest