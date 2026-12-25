# Problem: 283. Move Zeroes
# Date: Dec 25, 2026

# Approach: two pointers, same direction
# Time: O(n)
# Space: O(1)

# Mental model: I travel through the seats. When a place is empty, no action.
# When there is a number, I move it to the first vacant position. First free
# seat changes only when you seat someone.

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        empty=0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[i],nums[empty]=nums[empty],nums[i]
                empty+=1 #After a non zeor values moves to empty slot, move empty to next slot

#if empty+=1 points to a non zero seat, the person swaps seat with himself so no change because that means there is no empty seat between last person seat and here.