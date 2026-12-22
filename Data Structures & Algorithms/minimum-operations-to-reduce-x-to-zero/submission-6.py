class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        n=len(nums)
        s=sum(nums)
        if x>s :
            return -1
        cur_sum,i=0,0
        res=n+1
        for r in range(n):
            cur_sum+=nums[r]
            while i<=r and  cur_sum > s-x:
                cur_sum-=nums[i]
                i+=1
            if cur_sum==s-x:
                res=min(res,n-(r-i+1))
        return -1 if res==n+1 else res