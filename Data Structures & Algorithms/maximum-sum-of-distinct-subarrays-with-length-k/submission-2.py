class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        res,n=0,len(nums)
        cur=set()
        curS=0
        i,j=0,0
        while i<n :
            if nums[i] in cur :
                while j<=i and nums[j]!=nums[i]:
                    cur.remove(nums[j])
                    curS-=nums[j]
                    j+=1
                j+=1
                i+=1
            else :
                cur.add(nums[i])
                curS+=nums[i]
                i+=1
            while i-j>k:
                cur.remove(nums[j])
                curS-=nums[j]
                j+=1
            if i-j == k:
                res=max(res,curS)
                cur.remove(nums[j])
                curS-=nums[j]
                j+=1

        return res
