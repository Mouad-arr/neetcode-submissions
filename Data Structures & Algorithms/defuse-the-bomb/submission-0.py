class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        if k==0:
            return [0]*len(code)
        n=len(code)
        k_neg=False
        if k<0:
            code=code[::-1]
            k*=-1
            k_neg=True
        extended=code+code
        s=0
        i=1
        while i<=k:
            s+=code[i]
            i+=1
        res = [0]*n
        res[0]=s
        while i-k<n :
            s-=extended[i-k]
            s+=extended[i]
            res[i-k]=s
            i+=1
        if k_neg:
            return res[::-1]
        return res
        