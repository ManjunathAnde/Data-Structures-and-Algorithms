# Problem: 424. Longest Repeating Character Replacement
# Date: Dec 24, 2026

# Approach: changing sliding window with a hash map of letter counts.
#           Chop while (window length - most common count) > k.
# Time: O(n), max() looks at 26 letters at most
# Space: O(1), the map holds at most 26 letters

# Mental model: a thread of many colors, and I can repaint k beads. I keep
# the most common color, so beads to repaint = total beads - most common.
# Too many to repaint? Chop from the left. Long goes OUT, so I measure
# after the while.

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #To track frequency and letters, a HashMap would be a good one. 
        #I don't know how many get chopped so this is mostly a left-right version problem. 
        #For longest or maximum-length problems, measuring happens outside the while, 
        # after the while loop entirely runs, because inside the while, we are trying to get the most of it. 
        # For shortest problems, the measuring happens inside the while. 

        left=0
        best=0
        count={}
        for right in range(len(s)):
            if s[right] not in count:
                count[s[right]]=1
            else:
                count[s[right]]+=1
    
            while ((right-left+1)-max(count.values())) > k: #total wnindow - frequency of most repeating value will get the count of the order value
                count[s[left]]-=1
                left+=1
            length=right-left+1

            if best<length:
                best=length 


        return best

