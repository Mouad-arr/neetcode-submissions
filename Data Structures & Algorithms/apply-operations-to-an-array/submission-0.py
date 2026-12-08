class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        l,r=0,1
        n=len(nums)
        while r<n :
            if nums[l]==nums[r]:
                nums[l]*=2
                nums[r]=0
            l+=1
            r+=1
        res=[0]*n
        i,j=0,0
        while i<n :
            if nums[i]!=0:
                res[j]=nums[i]
                j+=1
            i+=1
        return res