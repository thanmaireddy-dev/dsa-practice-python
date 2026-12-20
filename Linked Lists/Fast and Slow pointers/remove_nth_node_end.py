def remove_nth_node_from_end(head):
    current=head
    length=0
    while current is not None:
        length+=1
        current= current.next
    if length==n:
        return head.next
    current=head
    for i in range(length-n-1):
        current= current.next
    if not current.next:
        return None
    current.next= current.next.next
    return head