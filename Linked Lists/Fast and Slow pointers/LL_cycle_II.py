def linkedlist_cycle(head):
    fast= slow= head
    while fast is not None and fast.next is not None:
        fast= fast.next.next
        slow= slow.next
        if slow==fast:
            while head!=slow:
                head= head.next
                slow= slow.next
            return slow
    return None