# Doubly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DLL:
    def __init__(self):
        self.head = None

    # 1. Insert at Beginning
    def insert_begin(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    # 2. Insert at End
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    # 3. Insert at Specific Position (starts from 1)
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_begin(data)
            return

        temp = self.head
        i = 1

        while temp is not None and i < pos - 1:
            temp = temp.next
            i += 1

        if temp is None:
            print("Invalid position")
            return

        new_node = Node(data)
        new_node.next = temp.next
        new_node.prev = temp

        if temp.next is not None:
            temp.next.prev = new_node

        temp.next = new_node

    # 4. Delete from Beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
            return

        self.head = self.head.next

        if self.head is not None:
            self.head.prev = None

        print("Node deleted")

    # 5. Delete from End
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            print("Node deleted")
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.prev.next = None
        print("Node deleted")

    # 6. Delete by Value
    def delete_value(self, data):
        temp = self.head

        while temp is not None:
            if temp.data == data:
                if temp.prev is None:
                    self.delete_begin()
                elif temp.next is None:
                    self.delete_end()
                else:
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev
                    print("Node deleted")
                return

            temp = temp.next

        print("Data not found")

    # 7. Search an Element
    def search(self, data):
        temp = self.head
        pos = 1

        while temp is not None:
            if temp.data == data:
                print("Element found at position:", pos)
                return

            temp = temp.next
            pos += 1

        print("Element not found")

    # 8. Count Nodes
    def count(self):
        temp = self.head
        count = 0

        while temp is not None:
            count += 1
            temp = temp.next

        print("Count nodes:", count)

    # 9. Reverse Linked List
    def reverse(self):
        temp = self.head
        prev_node = None

        while temp is not None:
            next_node = temp.next
            temp.next = temp.prev
            temp.prev = next_node
            prev_node = temp
            temp = next_node

        self.head = prev_node
        print("Linked list reversed")

    # 10. Display Forward
    def display_forward(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # 11. Display Backward
    def display_backward(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")


# Main Program
d1 = DLL()

while True:
    print("\n======= DOUBLY LINKED LIST =======")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Specific Position")
    print("4. Delete from Beginning")
    print("5. Delete from End")
    print("6. Delete by Value")
    print("7. Search an Element")
    print("8. Count Nodes")
    print("9. Reverse Linked List")
    print("10. Display Forward")
    print("11. Display Backward")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter value: "))
        d1.insert_begin(data)
        print("Inserted at beginning")

    elif choice == 2:
        data = int(input("Enter value: "))
        d1.insert_end(data)
        print("Inserted at end")

    elif choice == 3:
        data = int(input("Enter value: "))
        pos = int(input("Enter position: "))
        d1.insert_position(data, pos)

    elif choice == 4:
        d1.delete_begin()

    elif choice == 5:
        d1.delete_end()

    elif choice == 6:
        data = int(input("Enter value to delete: "))
        d1.delete_value(data)

    elif choice == 7:
        data = int(input("Enter value to search: "))
        d1.search(data)

    elif choice == 8:
        d1.count()

    elif choice == 9:
        d1.reverse()

    elif choice == 10:
        d1.display_forward()

    elif choice == 11:
        d1.display_backward()

    elif choice == 12:
        print("Exit program")
        break

    else:
        print("Invalid choice")
