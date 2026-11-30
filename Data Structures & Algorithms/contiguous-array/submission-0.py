class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        n=len(nums)
        prefSum=[0]*n
        prefSum[0]=nums[0]
        for i in range(1,n):
            prefSum[i]=prefSum[i-1]+nums[i]
        if n%2==0 and n//2==prefSum[n-1]:
            return n
        i=1
        while i<n :
            if (n-i)%2!=0:
                i+=1
                continue
            if (n-i)//2 == prefSum[n-i-1]:
                return n-i
            if (n-i)//2 == (prefSum[n-1]-prefSum[i-1]):
                return n-i
            i+=1
        return 0