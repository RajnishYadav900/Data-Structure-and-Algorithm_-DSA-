class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Singlylinkedlist:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def insert(self, value, new_data):
        temp = self.head
        prev = None

        if temp and temp.data == value:
            new_node = Node(new_data)
            new_node.next = self.head
            self.head = new_node
            return

        while temp:
            if temp.data == value:
                new_node = Node(new_data)
                prev.next = new_node
                new_node.next = temp
                return
            prev = temp
            temp = temp.next
    print("data not found")

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


if __name__ == "__main__":
    sl = Singlylinkedlist()
    sl.append(5)
    sl.append(50)
    sl.append(45)
    sl.append(32)
    sl.append(15)

    print("Before insert:")
    sl.display()

    sl.insert(45, 40)
    print("After insert:")
    sl.display()