# Problem: Valid Palindrome
# Date: 21 Sep 2026

# Approach: Have two pointers: one at start and one at end. Keep bringing them towards each other one step 
#at a time and whenever both point to a different value, return false.
#Do until left>=right and whenever a non alphanumeric character comes, keep skipping until valid char on one end so 
#that the right and left are equal spaces away from their respective start positions.

# Time: O(n) - one pass 
# Space: O(1) - only two fixed variables
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum(): #keep skipping until you get alnum
                left += 1                    # skip junk on the left
            while left < right and not s[right].isalnum():
                right -= 1                   # skip junk on the right 
            if s[left].lower() != s[right].lower():
                return False                 # mismatch
            left += 1
            right -= 1
        return True                          # fingers met, all matched

               