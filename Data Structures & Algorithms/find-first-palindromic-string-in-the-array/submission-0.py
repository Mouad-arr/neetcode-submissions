class Solution:
    def isPalind(self, word):
        n=len(word)
        if n<=1 :
            return True
        l,r=0,n-1
        while l<r:
            if word[l]!=word[r]:
                return False
            l+=1
            r-=1
        return True
    def firstPalindrome(self, words: List[str]) -> str:
        for word in words :
            if self.isPalind(word):
                return word
        return ""
