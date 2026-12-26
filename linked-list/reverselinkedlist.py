# Problem: 206. Reverse Linked List
# Date: 2026-12-26

# Approach: Two pointers, prev and curr. Save next, flip the link, move both up
# Time: O(n)
# Space: O(1)

# Mental model:
#people are in a queue and are rearranging themselveS: 
# One guy says , once I go they may not remember who is next to him so 
# somebody take a note {nextbox} and he will point to his previous person. T
# Then he will say the next person who will become current should point me and
# that pointing is done by {curr.next=prev} so prev should be me so next guy points to me 
# and this should happen before i lose my current status

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr=head
        prev=None
        while curr is not None:
            nextbox=curr.next
            curr.next=prev
            prev=curr
            curr=nextbox
        return prev