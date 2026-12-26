# Problem: 704. Binary Search
# Date: 2026-12-26 

# Approach: Two pointers, check the middle, drop the half that can't have the target
# Time: O(log n)
# Space: O(1)

# Mental model:
#In each iteration, the search space for target will be reduced into almost half.
#hence time is o of logn and space is o of 1

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left=0
        right=len(nums)-1

        #as long as left and right do not cross each other and also if there is only one elem , 
        # left and right becomes 0 and the loop should still run
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                return mid
            if nums[mid]>target:
                right=mid-1
            elif nums[mid]<target:
                left=mid+1
        return -1