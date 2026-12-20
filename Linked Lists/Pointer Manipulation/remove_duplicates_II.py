def deleteDuplicates(head):
    seen={}
    current=head
    while current is not None:
        if current.val in seen:
            seen[current.val]+=1
        else:
            seen[current.val]=1
            current= current.next
    dummy= ListNode('D')
    tail=dummy
    current=head
    while current is not None:
        if seen[current.val]==1:
            tail.next= ListNode(current.val)
            tail= tail.next
        current= current.next
    return dummy.next