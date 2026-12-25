class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        curr=0
        n=len(nums)
        count=0
        i,j=0,0
        while i<n :
            if curr < k:
                while i<n and nums[i]%2==0:
                    i+=1
                if i<n and nums[i]%2!=0 :
                    curr+=1
                    i+=1
            if curr==k :
                left,right=j,i
                while left<=i and nums[left]%2==0:
                    left+=1
                while right <n and nums[right]%2==0:
                    right+=1
                count += 1+ (left-j+1)*(right-i) +(left-j)
                j=left+1
                curr-=1
                i=right
        return count
            
                
