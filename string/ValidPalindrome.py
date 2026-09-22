# Problem: Valid Palindrome
# Date: 21 Sep 2026

# Approach: Clean the string by keeping only alphanumeric characters and lowercasing them.
# Then compare the cleaned string to its reverse using slicing [::-1].
# If they match, it's a palindrome.

# Time: O(n) - one pass to clean, one pass to reverse
# Space: O(n) - storing the cleaned string and its reverse

class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_string = ""
        for char in s:
            if char.isalnum(): #checking if char is alphanumeric
                cleaned_string += char.lower()
        return cleaned_string == cleaned_string[::-1] #comparing with reversed string in one go