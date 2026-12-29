class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        m=max(nums)
        n=len(nums)
        count=0
        res=0
        i,j=0,0
        while i<n :
            if nums[i]==m:
                count+=1
            i+=1
            if count==k:
                res += n-i+1
                while j<i and nums[j]!=m:
                    j+=1
                    res+=1*(n-i+1)
                j+=1
                count-=1
        return res