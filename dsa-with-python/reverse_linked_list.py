from linked_list import LinkedList


def reverse_a_linked_list(linked_list) -> LinkedList:
    prev = None
    iter = linked_list.head

    while iter is not None:
        temp = iter
        iter = iter.next
        temp.next = prev
        prev = temp

    reverse_linked_list = LinkedList()
    reverse_linked_list.head = prev
    return reverse_linked_list


if __name__ == "__main__":
    list = LinkedList()
    list.add_first(100)
    list.add_last(200)
    list.add_last(30)

    print(list)
    print(reverse_a_linked_list(list))
