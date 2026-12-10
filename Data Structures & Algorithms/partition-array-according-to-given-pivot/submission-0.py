class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        greater,equal=0,0
        n=len(nums)
        for num in nums :
            if num<pivot :
                greater+=1
            elif num==pivot:
                equal+=1
        res=[0]*n
        i,j,k=0,greater,greater+equal
        p=0
        while p < n :
            if nums[p]<pivot :
                res[i]=nums[p]
                p+=1
                i+=1
            elif nums[p]>pivot :
                res[k]=nums[p]
                k+=1
                p+=1
            else :
                res[j]=nums[p]
                j+=1
                p+=1
        return res