# Problem: 1004. Max Consecutive Ones III
# Date: Dec 22, 2026

# Approach: changing sliding window, count the zeros inside it
# Time: O(n), each bead enters once and leaves at most once
# Space: O(1), only a few numbers

# Mental model: 1 is a white bead, 0 is a black one, and I'm allowed k
# black beads on my thread. When there are too many, I chop from the
# left until I lose one black bead. White ones on the way go too, since
# I can't break the thread from the middle.

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        best = 0
        left = 0
        zeroes = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeroes += 1
            while zeroes > k:            # too many black beads
                if nums[left] == 0:
                    zeroes -= 1
                left += 1                # chop, black or white
            length = right - left + 1
            if length > best:
                best = length
        return best