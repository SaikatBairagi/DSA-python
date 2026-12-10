class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __repr__(self):
        return self.data


class LinkedList:
    def __init__(self, list=None):
        self.head = None
        if list is not None:
            node = Node(list[0])
            self.head = node
            print(self.head)
            for item in list[1:]:
                node.next = Node(item)
                node = node.next

    def __repr__(self):
        node = self.head
        nodes = []
        while node is not None:
            nodes.append(node.data)
            node = node.next
        nodes.append("None")
        return " -> ".join(nodes)

    def add_first(self, item):
        first_node = Node(item)
        first_node.next = self.head
        self.head = first_node

    def add_to_last(self, item):
        last_node = Node(item)
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = last_node
