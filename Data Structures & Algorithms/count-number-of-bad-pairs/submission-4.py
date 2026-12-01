class Solution:
    def countBadPairs(self, nums: List[int]) -> int:
        n=len(nums)
        mp = defaultdict(int)
        for i in range(n):
            mp[nums[i]-i]+=1
        goods=0
        for k,v in mp.items():
            goods += (v * (v - 1)) // 2
        return ((n-1)*n)//2 - goods
            