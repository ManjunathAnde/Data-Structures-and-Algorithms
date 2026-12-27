# Problem: 141. Linked List Cycle
# Date: 2026-12-27 (rewrite)

# Approach: Two pointers, slow moves one, fast moves two. If they meet, there's a cycle
# Time: O(n)
# Space: O(1)

# Mental model:
#a rabbit and a turtle start at the same point, rabbit hops two units and turtle moves one unit only per one iteration. 
# If rabbit and turtle meet at any iteration again , then cycle exist, otherwise it doesnt
#You dont compare at the starting point itself. You try finding out if they meet again.

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        slow=head
        fast=head

        while fast and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
            if slow is fast:
                return True
        return False

#A hashset approach uses O(1) lookup per iteration and total O(n) time with o(n) space.