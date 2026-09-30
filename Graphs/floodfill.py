class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        original = image[sr][sc] #starting pixel, we are storing its color
        m=len(image) #m -- rows of the grid
        n=len(image[0]) #n - columns of the grid
        def dfs(r,c): #dfs function with recursion and base cases
            if r<0 or c<0 or r>=m or c>=n: #if rows/cols go less than 0 or rows/cols go beyond existing ones
                return #indexing in list starts with 0 so it is acceptable value for r,cv
            elif image[r][c]!= original: #if the pixel doesnt have original color, skip
                return
            elif image[r][c] == color: #if it already has target color, skip
                return
            image[r][c]=color # change the pixel's color to target color
            dfs(r-1,c) #top neighbour
            dfs(r,c+1) #right neighbour
            dfs(r+1,c) #bottom
            dfs(r,c-1) #left

        dfs(sr,sc) #start the function from starting pixel
        return image#return final grid image
        
        
