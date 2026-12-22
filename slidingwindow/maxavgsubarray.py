# Problem: 643. Maximum Average Subarray I
# Date: Dec 22, 2026

# Approach: fixed sliding window. Build the first window's sum, then slide:
#           subtract the element leaving, add the element entering,
#           and keep the best average.
# Time: O(n)
# Space: O(1)

# Mental model: 5 rooms with bananas. I send one person to count the first
# 2 rooms, and he writes the total on a notepad. For the next 2 rooms, he
# removes the first room's bananas and adds the third room's. He never
# recounts the rooms in the middle.

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        addup = 0
        for i in range(k):
            addup += nums[i]
        currentavg = addup / k
        bestavg = currentavg

        for i in range(k, len(nums)):
            addup = addup - nums[i - k] + nums[i]
            currentavg = addup / k
            if currentavg > bestavg:
                bestavg = currentavg
        return bestavg