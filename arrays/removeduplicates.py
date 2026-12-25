# Problem: 26. Remove Duplicates from Sorted Array
# Date: Dec 25, 2026

# Approach: two pointers, same direction
# Time: O(n)
# Space: O(1)

# Mental model: We start with giving first seat to firsts element so we start checking from second element
# During this check, if we get a diff element than the one w ejust gave seat to, it is unique.
# #So, we give next seat to that element and increase seat by 1 to make sure we put the seat
# for the upcoming unique element in the right place. 
# If I find a new elem, the next best seat is for them. 
# 


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seat=1
        for i in range(1,len(nums)):
            if nums[i]!=nums[seat-1]: #is it diff person than the one i gave seat to
                nums[i],nums[seat]=nums[seat],nums[i]
                seat+=1
        return seat