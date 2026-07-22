# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        vals = set()
        cur = head

        while cur:
            vals.add(cur)
            cur = cur.next
            if cur in vals:
                return True
        return False
        
        