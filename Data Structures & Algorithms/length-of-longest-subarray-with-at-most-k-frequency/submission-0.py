class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        n,ans=len(nums),0
        mp={}
        i,j=0,0
        while i<n :
            if nums[i] not in mp:
                mp[nums[i]]=1
            elif mp[nums[i]]<k:
                mp[nums[i]]+=1
            else:
                while j<i and nums[j]!=nums[i]:
                    j+=1
                j+=1
            i+=1
            ans=max(ans,i-j)
        return ans