class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        res=[]
        n=len(nums)
        i=0
        while i<n :
            if nums[i]<=0:
                i+=1
                continue
            else:
                j=nums[i]
                nums[i]=0
                while True:
                    if nums[j-1]<=0:
                        nums[j-1]-=1
                        break
                    else:
                        k=nums[j-1]
                        nums[j-1]=-1
                        j=k
                i+=1
        for i in range(n):
            if nums[i]==-2:
                res.append(i+1)
        return res
