class Solution:
    def bagOfTokensScore(self, tokens: List[int], power: int) -> int:
        n=len(tokens)
        score=0
        if n==0:
            return 0
        tokens.sort()
        if power >= tokens[0]:
            s=0
            left,right=0,n-1
            while left<=right:
                if power>=tokens[left]:
                    power-=tokens[left]
                    s+=1
                    score=max(score,s)
                    left+=1
                else :
                    power+=tokens[right]
                    s-=1
                    right-=1
        return score
        
