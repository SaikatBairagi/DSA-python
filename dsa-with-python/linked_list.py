class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_first(self, val: int):
        node = Node(val)
        if self.head is None:
            self.head = node
            self.tail = node
            return
        node.next = self.head
        self.head = node

    def add_last(self, val: int):
        node = Node(val)
        if self.head is None:
            self.head = node
            self.tail = node
            return
        self.tail.next = node
        self.tail = node  # Reassiging the tail to point the last

    def add_middle(self, val, index: int):
        if type(index) is not int:
            raise ValueError("Index must be an int")

        if index == 0:  # Inserting as a first element
            self.add_first(val)

        temp = self.head
        for i in range(index - 1):  # Loop till previous element of Index
            if temp is None:
                print(f"Index {index} is greater than the size of LinkedList: {i + 1}")
                return
            temp = temp.next

        node = Node(val)
        # Inserting the Node in the middle as pointers are reassigned
        node.next = temp.next
        temp.next = node

    def pop_front(self):
        if (
            self.head is None or self.head.next is None
        ):  # Checking the List has None or 1 Element
            self.head = None
            self.tail = None
            return

        pop_node = self.head
        self.head = self.head.next
        pop_node.next = None

    def pop_end(self):
        if self.head is None or self.head.next is None:
            self.head = None
            self.tail = None
            return
        pop_node = self.head
        print(f"before the iteration: {self.head.val}")
        prev = None
        while pop_node.next is not None:
            prev = pop_node
            pop_node = pop_node.next

        prev.next = None
        self.tail = prev
        pop_node.next = None
        print(f"Head: {self.head.val}")
        print(f"tail: {self.tail.val}")

    def __repr__(self) -> str:
        elements = []
        temp = self.head

        while temp is not None:
            elements.append(str(temp.val))
            temp = temp.next

        elements.append("None")
        return " -> ".join(elements)
