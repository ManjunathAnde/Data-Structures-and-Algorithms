# Problem: 88. Merge Sorted Array
# Date: Dec 25, 2026

# Approach: three pointers, starting from the end
# Time: O(m + n)
# Space: O(1)

# Mental model:
# 1. we can't move nums2 as one block or nums1 as one block and just merge
#    the pieces. We go element by element, and we start the comparison from
#    the end because the empty spaces are at the end.
# 2. if the values in j are completed, all the empty spaces in nums1 are
#    taken, and the rest of nums1 is already sorted. So I don't have to
#    write anything outside the while loop.

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        seat=m+n-1
        i=m-1
        j=n-1
        while j!=-1:
            if i>=0 and nums1[i]>nums2[j]: #also condition to go to next block if nums1 runs out of places or goes beyond first element 
                nums1[i],nums1[seat]=nums1[seat],nums1[i]
                i-=1
                seat-=1
            elif i>=0 and nums1[i]==nums2[j]:
                nums1[i],nums1[seat]=nums1[seat],nums1[i]
                i-=1
                seat-=1
            else: #num1 may roun out of elems and i may become -1 so in such a case, 
            #we can proceed to make j into the empty slots directly without comparison
                nums2[j],nums1[seat]=nums1[seat],nums2[j]
                j-=1
                seat-=1