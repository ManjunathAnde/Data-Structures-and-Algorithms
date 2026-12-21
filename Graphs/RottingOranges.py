from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        fresh=0
        minutes=0
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        q=deque()#initialize first to prevent being rebuilt each time in the loop

        for r in range(m): #FULL SCAN SNAPSHOT TO GET ROTTEN ONES IN LINE , FRESH ONES COUNT, USUALLY CAPTURES THE INITIALLY ROTTEN ONE FROM WHICH ROTTING WILL SPREAD
            for c in range(n):
                if grid[r][c]==2:
                    q.append((r,c))
                if grid[r][c]==1:
                    fresh+=1

        while q and fresh>0:
           
            for _ in range(len(q)):# q is the waiting room for rotten ones waiting to rot their numbers in their minute ; each rotten one has to wait for its minute slot to rot its neighbours
                r, c= q.pop() #from here until end of iteratoin is what happens in one minute span.
                for dr, dc in directions: #unpack tuples and dr takes x and dc takes y in each pair
                    nr, nc = r+dr, c+dc #finding bottom, top, left, right neighbours, with one neighbour in one iteration
                    if nr>=0 or nc>=0 or nr<m or nc<n or grid[nr][nc]==1: #positive conditions
                        grid[nr][nc]=2 #rotting neighbours in 4 direction adjacent only of the only current rotten oranges in the deque
                        fresh-=1
                        q.append((nr,nc))
                minutes+=1
        return minutes if fresh==0 else -1




 