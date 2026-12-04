class Solution:
    def countUnguarded(self, m: int, n: int, guards: List[List[int]], walls: List[List[int]]) -> int:
        grid=[[0]*n for _ in range(m) ]
        for guard in guards:
            grid[guard[0]][guard[1]]=1
        for wall in walls :
            grid[wall[0]][wall[1]]=2
        for guard in guards :
            rw,col=guard[0],guard[1]
            j=col-1
            while j>=0 and grid[rw][j]<=0 :
                grid[rw][j]=-1
                j-=1
            i=rw-1
            while i>=0 and grid[i][col]<=0:
                grid[i][col]=-1
                i-=1
            j=col+1
            while j<n and grid[rw][j]<=0 :
                grid[rw][j]=-1
                j+=1
            i=rw+1
            while i<m and grid[i][col]<=0:
                grid[i][col]=-1
                i+=1
        count=0
        for row in grid :
            for c in row :
                if c==0:
                    count+=1
        return count