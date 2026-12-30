# Problem: 56. Merge Intervals
# Date: 2026-12-30

# Approach: sort by start, then stretch the last block or add a new one
# Time: O(n log n), because of the sort
# Space: O(n), for the answer

# Mental model:
# A cricket ground owner is writing down the occupancy timings of his ground
# Different people hand him the slots they went {the ground has several pitches}
# So instead of writing each intervals , he merges the intervals and writes final interval my merging whenver overlap
# Otherwise, he directly writes given interval

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort() #Sort first to make sure the first interval goes into answer
        answer=[]
        answer.append(intervals[0]) #The first sorted pair in the list has nothing to be compared to and goes right away

        for pair in intervals[1:]:
            if pair[0]<=answer[-1][1]: #in [[1,3],[2,6]], if 2<=3 then intervals overlaps and has to be merged
                answer[-1][1] = max(answer[-1][1], pair[1]) #to merge both, we should find max of both ends and with the same start, we have to change the end of the interval in answer by taking max of 3 and 6
            else:
                answer.append(pair)
        return answer


#Sorting is important because it makes sure pairs are in consecutive 
# increasing order so that a check with last pair is enough for seeing if they overlap

'''[1,3]   [8,10]   [2,6]
Go left to right. After two slips:
answer = [[1,3], [8,10]]

Now [2,6] walks in. Your code only looks at the last block, [8,10]. 
But [2,6] really overlaps [1,3], which is further back. 
Your code never looks there, so the answer comes out wrong.'''
            
        