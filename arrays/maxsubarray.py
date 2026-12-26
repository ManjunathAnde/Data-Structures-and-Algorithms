# Problem: 53. Maximum Subarray
# Date: 2026-12-26

# Approach: One pass, carry a running total, drop it when it goes negative,
#           keep the highest total so far (Kadane's algorithm)
# Time: O(n)
# Space: O(1)

# Mental model:
# If our carrying total is negative, that would bring down the next number.
# If next is positive, it will make it less positive, and if next is negative,
# it makes it more negative. So it brings it left in both cases, and the next
# number is better off without this carrying total.
#
# So if carrying total is negative, make carrying total nums[i]. That discards
# the carrying total so far and assigns the current element as carrying total,
# because the current element is better off by itself than combined with a
# negative carrying total, which would only bring it down.
#
# Why highesttotal: I can't stop, because I don't know what is forward, and I
# can't jump over an element. When I reach the end, I may realize there was a
# different patch somewhere in the front whose sum is the highest. If my
# carrying total gets corrupted by more negative elements, I lose that patch.
# So I have to remember it.

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        carryingtotal=nums[0]
        highesttotal=nums[0]
        for i in range(1,len(nums)):
            if carryingtotal<0:
                carryingtotal=nums[i]
            else:
                carryingtotal+=nums[i]
            if carryingtotal>highesttotal:
                highesttotal=carryingtotal
        return highesttotal
#Kadane's algorithm = walk once, carry a running total,
# drop it when it goes negative, remember the highest. 