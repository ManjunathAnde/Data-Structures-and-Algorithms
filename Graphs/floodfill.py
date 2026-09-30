class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        original = image[sr][sc]
        m=len(image)
        n=len(image[0])
        def dfs(r,c):
            if r<0 or c<0 or r>=m or c>=n:
                return
            elif image[r][c]!= original:
                return
            elif image[r][c] == color:
                return
            image[r][c]=color
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r+1,c)
            dfs(r,c-1)

        dfs(sr,sc)
        return image
        
        
