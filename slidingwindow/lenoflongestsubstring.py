# Problem: 3. Longest Substring Without Repeating Characters
# Date: Dec 22, 2026

# Approach: changing sliding window with a set. For every new letter:
#           make room, add it, measure the window.
# Time: O(n), each letter enters once and leaves at most once
# Space: O(n) worst case, when all letters are different

# Mental model: I need a thread of unique beads, so I build it color by
# color and count the beads after each one I add. Whenever I get a color
# that's already on my thread, I keep chopping beads off the left until
# I can add that bead and the thread stays all unique.

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        best = 0
        left = 0  # window starts at the beginning of the string

        for right in range(len(s)):
            while s[right] in seen:      # this color is already on the thread
                seen.remove(s[left])     # chop the leftmost bead
                left += 1                # the thread now starts one later
            seen.add(s[right])           # now it can join
            length = len(seen)
            if best < length:
                best = length
        return best