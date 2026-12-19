class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        n=len(colors)
        i,j=0,1
        count=0
        while i<n :
            while j-i < k and colors[(j-1)%n]!=colors[j%n]:
                j+=1
            if j-i==k:
                count+=1
                i+=1
            else:
                i=j
                j=i+1
        return count
            