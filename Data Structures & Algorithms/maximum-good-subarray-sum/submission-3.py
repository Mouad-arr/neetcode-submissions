class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        ans=-float('INF')
        n=len(nums)
        pref=[0]*(n+1)
        pref[1]=nums[0]
        for i in range(1,n):
            pref[i+1]=nums[i]+pref[i]
        min_pref = {}
        for j in range(n):
            for target in (nums[j] - k, nums[j] + k):
                if target in min_pref:
                    ans = max(ans, pref[j + 1] - min_pref[target])
            min_pref[nums[j]] = min(
                min_pref.get(nums[j], float('inf')),
                pref[j]
            )
        if ans == -float('INF'):
            return 0
        return ans