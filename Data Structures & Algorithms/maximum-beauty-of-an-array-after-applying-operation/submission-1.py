class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        nums.sort()
        n=len(nums)
        i,j=0,0
        ans=0
        cur =0
        while i<n :
            while j<i and nums[i]-nums[j]>2*k:
                j+=1
                cur-=1
            cur+=1
            i+=1
            ans=max(cur,ans)
        return ans
            
        