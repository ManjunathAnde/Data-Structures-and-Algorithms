# Problem: 209. Minimum Size Subarray Sum
# Date: Dec 24, 2026

# Approach: changing sliding window with a running total. While there's
#           enough, measure, then chop from the left to make it smaller.
# Time: O(n), each number enters once and leaves at most once
# Space: O(1)

# Mental model: I walk through rooms collecting bananas and need at least
# target. Once I have enough, I count my rooms, then give up the leftmost
# room and see if it's still enough. I want the fewest rooms.

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0
        best=len(nums)+1
        running=0
        for right in range(len(nums)):
            running+=nums[right]

            while running>=target:
                length=right-left+1 #measure when the window is good as length will go bad at end of last working while loop
                running-=nums[left]
                left+=1
                if length<best:
                    best=length
        if best==len(nums)+1:
            return 0

        return best
                
        