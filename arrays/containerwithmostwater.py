# Problem: 11. Container With Most Water
# Date: 2026-12-31

# Approach: two pointers from both ends, always move the shorter wall
# Time: O(n), each wall is visited once
# Space: O(1)

# Mental model:
# It is okay to drop the shorter one because it has had its best chance.
# Height-wise, it is the short wall, so pairing it with any big number,
# like 1,000, would still have the same height.
# Width-wise, we are coming from the outside, so in the very first chance
# itself, it is paired with the farthest element possible.

class Solution:
    def maxArea(self, height: list[int]) -> int:
        bestwater=0
        left=0
        right=len(height)-1

        while left<right:#not <= because you cant store water with one wall
            smaller_height=min(height[left],height[right])
            
            width=right-left
            currentwater=smaller_height*width
            if currentwater>bestwater: 
                bestwater=currentwater
            
            if height[left]<height[right]: #always move the smaller height wall to see if you can get any better pair to trap more water
                left+=1 #move left front
            else:
                right-=1 #move right back
        return bestwater

#Every time you move the shorter wall, you're saying 
# "this wall has already had its best chance, I'm done with it.