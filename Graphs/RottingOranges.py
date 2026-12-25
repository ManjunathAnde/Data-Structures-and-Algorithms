# Problem: 994. Rotting Oranges
# Date: Dec 25, 2026 (redo)

# Approach: they asked min no of minutes so bfs
# Time: O(rows * cols)
# Space: O(rows * cols)

# Mental model: a minute goes up when all rotten oranges ruin 4 directionally
# adjacent fresh oranges, like all current set of rotten oranges

from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        queue= deque()
        fresh=0
        minutes=0
        for r in range(rows): #rotting happens during the minute 
            for c in range(cols):#so we will be prepared before the minute
                if grid[r][c]==2:
                    queue.append((r,c))
                if grid[r][c]==1:
                    fresh+=1 #Snapshot before minute 1

        while fresh>0 and queue: #firstly, there should be fresh oranges to rot
            #if there are fresh oranges, there should be adjacemt rotten oranges to rot it
            #if such rotten oranges are not beside, fresh remains fresh and we return -1

            for _ in range(len(queue)):
                r,c=queue.popleft() #it should rot 4 side adjacent oranges, it is the rotter

                if r-1>=0 and grid[r-1][c]==1: #c will be valid as it came from dequeu
                    grid[r-1][c]=2 #rot it
                    fresh-=1
                    queue.append((r-1,c)) #becomes the next rotter in queue
                if c-1>=0 and grid[r][c-1]==1: 
                    grid[r][c-1]=2 #rot it
                    fresh-=1
                    queue.append((r,c-1)) #becomes the next rotter in queue
                if r+1<rows and grid[r+1][c]==1:
                    grid[r+1][c]=2 #rot it
                    fresh-=1
                    queue.append((r+1,c)) #becomes the next rotter in queue
                if c+1<cols and grid[r][c+1]==1: 
                    grid[r][c+1]=2 #rot it
                    fresh-=1
                    queue.append((r,c+1)) #becomes the next rotter in queue
            minutes+=1 #one min passes after all current level rottersrots its 4 directional applicable neighbouts
        return minutes if fresh==0 else -1

#when r+1, only check if it can go beyond bottom boundary so if r+1<rows
#when r-1, check only if it can go eyond top so if r-1>=0