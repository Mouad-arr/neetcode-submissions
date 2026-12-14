class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        ans=0
        n=len(colors)
        i=0
        while i<n-1:
            mx=0
            sm=0
            while i<n-1 and colors[i]==colors[i+1]:
                mx=max(neededTime[i],mx)
                sm+=neededTime[i]
                i+=1
            if mx !=0:
                mx=max(neededTime[i],mx)
                sm+=neededTime[i]
            i+=1
            ans += sm-mx
        return ans
