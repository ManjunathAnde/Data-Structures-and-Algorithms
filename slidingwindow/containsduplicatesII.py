# Problem: 219. Contains Duplicate II
# Date: Dec 22, 2026

# Approach: sliding window of k + 1 numbers, kept in a set. Drop the one
#           that's too far back, check the new one, then add it.
# Time: O(n), each number enters once and leaves at most once
# Space: O(k), the set holds at most k + 1 numbers

# Mental model: if a group of numbers has been in the window, I already
# know they're fine. n-1 of them are already checked, so I only check the
# new one. As soon as the oldest number is more than k steps behind the
# new one, I remove it.

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = set()

        for i in range(len(nums)):           # i is the new number coming in
            if i > k:                        # the oldest one is now too far back
                seen.remove(nums[i - k - 1]) # leaving = i - window size (k + 1)
            if nums[i] in seen:              # same number within k steps
                return True
            seen.add(nums[i])
        return False