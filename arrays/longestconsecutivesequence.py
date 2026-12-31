# Problem: 128. Longest Consecutive Sequence
# Date: 2026-12-31

# Approach: hash set, count forward only from the start of each run
# Time: O(n)
# Space: O(n)

# Mental model:
# If I have 1,2,3,4,5 and then 7,8,9, these are two different stretches.
# If I check at each element, the previous element exists in the set,
# but if I go to 7 and check, 6 does not exist.
# That means the missing 6 has divided them into two different stretches.

#Checking if n-1 in numset means asking : is this a valid start to sequence or is it part of some other sequence
#Keep adding length and updating n until the next consecutive element is not in numset and that marks end of the sequence


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numset=set(nums)
        best=0
        for n in numset:
            if n-1 not in numset: #checking if the start of sequence is valid and if that elem is not already part of a sequence
                length=1
                while n+1 in numset:# you should keep adding length for every consecutive element present because presence of n has already been accounted for 
                    length+=1
                    n+=1
                if length>best: #after while condition fails , it means a sequence reached its end and we can update best length by comparing with length of that sequence if it is the longest so far
                    best=length
        return best