class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        if k==1:
            return nums
        res=[]
        n=len(nums)
        i,j=0,0
        while i<k-1:
            if nums[i]+1!=nums[i+1]:
                j=i+1
            i+=1
        if j==0:
            res.append(nums[i])
        else :
            res.append(-1)
        while i<n-1:
            if nums[i]+1==nums[i+1]:
                if i-j+2>=k:
                    res.append(nums[i+1])
                else:
                    res.append(-1)
                i+=1
            else:
                res.append(-1)
                j=i+1
                i+=1
        return res