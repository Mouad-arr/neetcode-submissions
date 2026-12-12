class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        skill.sort()
        ans=0
        n=len(skill)
        su = skill[0]+skill[n-1]
        ans+= skill[0]*skill[n-1]
        left,right=1,n-2
        while left<right:
            if skill[left]+skill[right]!=su:
                return -1
            ans+=skill[left]*skill[right]
            left+=1
            right-=1
        return ans