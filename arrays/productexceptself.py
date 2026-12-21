# Problem: 238. Product of Array Except Self
# Date: 2026-12-21

# Approach: Prefix and suffix products. Walk 1 (left to right): store the product of
# everything to the left of each spot in answer, using a running product. Reset running
# to 1. Walk 2 (right to left): multiply each spot by the product of everything to its
# right, using the running product again. Write first, then add the current number.
# Time: O(n) - two passes, one after the other
# Space: O(1) extra - only the running variable; the answer list is the output

# Mental model: I'm sitting in a chair. The bananas I get = the pile from all the
# people on my left x the pile from all the people on my right (piling = multiplying).
# My own banana never goes in my pile. Going left to right, I note "at this position
# I have this many", then the next person adds theirs to the pile and passes it on.
# Then I do the same from the right, and multiply it into what I already noted.


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        answer=[0]*n #creates a list with n slots and each slot containing zero 
        running=1 

        for i in range(n): #make a list in which products of all elems except self are there
            answer[i]=running
            running*=nums[i]
            
        running=1 #reset the supporter

        for i in range(n-1,-1,-1): #multiply the elements in previous list with corresponding product of all elem except self on right
            answer[i]*=running
            running*=nums[i]
        
        
        return answer

        