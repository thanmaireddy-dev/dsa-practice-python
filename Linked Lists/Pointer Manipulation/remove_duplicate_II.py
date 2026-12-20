def remove_duplicates_II(head):
    dummy= ListNode('D')
    dummy.next= head
    prev=dummy
    current=head
    while current is not None:
        if current.next and current.val==current.next.val:
            while current.next and current.val==current.next.val:
                current= current.next
            prev.next= current.next
        else:
            prev= prev.next
        current= current.next
    return dummy.next