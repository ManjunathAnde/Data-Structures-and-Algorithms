# Problem: 2. Add Two Numbers
# Date: 2026-12-28

# Approach: Walk both lists together, add digits plus carry, build with a dummy node
# Time: O(n), length of the longer list
# Space: O(1) extra, not counting the answer

# Mental model:
# Getting total on adding two digits {digit 1 from Linkedlist1 qnd digit 2 from Linkedlist2}, you get two components
#DIGIT- The one we write down {total%10} and the one we carry(total//10)
#It is always 10 because we carry whatever is greater than 9 should DIGIT Definition is upheld.

#Then we move to next value in linked list 1 and next in linked list 2. 
#If we run out of values in anyone, we consider them none and the condition near while loop asisgns 0 from thereon until we run of nodes in other linked list

#These DIGITS get added as node in a seperate linked list whose first node reference is dummy
#Curr is another reference which keeps moving
#They both start as stickers on the same box. curr keeps moving, dummy stays put.



# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        curr=dummy
        carry=0

        while l1 or l2 or carry:
            if l1:
                digit1=l1.val
            else:
                digit1=0
            if l2:
                digit2=l2.val
            else:
                digit2=0
            
            total=digit1+digit2+carry
            digit=total%10 #The digit we write below
            carry=total//10 #Digit we carry up

            curr.next=ListNode(digit)
            curr=curr.next

            l1=l1.next if l1 else None #returning None here would fail the checks near while loop and hence value will be taken as 0
            l2=l2.next if l2 else None

        return dummy.next

#Even after we run out of nodes in both lists, if there is a carry left, 
# total will be 0+0+1, so another node with value 1 gets created

        

            
        