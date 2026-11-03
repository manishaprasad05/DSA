# Circular Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CLL:
    def __init__(self):
        self.head = None

    # 1. Insert at Beginning
    def insert_begin(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        new_node.next = self.head
        temp.next = new_node
        self.head = new_node

    # 2. Insert at End
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    # 3. Insert at Specific Position (starts from 1)
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_begin(data)
            return

        if self.head is None:
            print("Invalid position")
            return

        temp = self.head
        i = 1

        while i < pos - 1 and temp.next != self.head:
            temp = temp.next
            i += 1

        if i != pos - 1:
            print("Invalid position")
            return

        new_node = Node(data)
        new_node.next = temp.next
        temp.next = new_node

    # 4. Delete at Beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
            print("Node deleted")
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        self.head = self.head.next
        temp.next = self.head
        print("Node deleted")

    # 5. Delete at End
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
            print("Node deleted")
            return

        temp = self.head

        while temp.next.next != self.head:
            temp = temp.next

        temp.next = self.head
        print("Node deleted")

    # 6. Delete by Value
    def delete_value(self, data):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == data:
            self.delete_begin()
            return

        temp = self.head

        while temp.next != self.head:
            if temp.next.data == data:
                temp.next = temp.next.next
                print("Node deleted")
                return

            temp = temp.next

        print("Data not found")

    # 7. Search an Element
    def search(self, data):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        pos = 1

        while True:
            if temp.data == data:
                print("Element found at position:", pos)
                return

            temp = temp.next
            pos += 1

            if temp == self.head:
                break

        print("Element not found")

    # 8. Count Nodes
    def count(self):
        if self.head is None:
            print("Count nodes: 0")
            return

        count = 0
        temp = self.head

        while True:
            count += 1
            temp = temp.next

            if temp == self.head:
                break

        print("Count nodes:", count)

    # 9. Reverse Circular Linked List
    def reverse(self):
        if self.head is None or self.head.next == self.head:
            print("List reversed")
            return

        last = self.head

        while last.next != self.head:
            last = last.next

        prev = last
        curr = self.head

        while True:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

            if curr == self.head:
                break

        self.head = prev
        print("List reversed")

    # 10. Display
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while True:
            print(temp.data, end=" <-> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(back to head)")

    # 11. Display in Reverse Order
    def display_reverse(self):
        if self.head is None:
            print("List is empty")
            return

        values = []
        temp = self.head

        while True:
            values.append(temp.data)
            temp = temp.next

            if temp == self.head:
                break

        print("Reverse order:", list(reversed(values)))


# Main Program
c1 = CLL()

while True:
    print("\n--- Circular Linked List ---")
    print("1. Insert at Begin")
    print("2. Insert at End")
    print("3. Insert at Specific Position")
    print("4. Delete at Begin")
    print("5. Delete at End")
    print("6. Delete by Value")
    print("7. Search an Element")
    print("8. Count Nodes")
    print("9. Reverse Circular Linked List")
    print("10. Display")
    print("11. Display in Reverse Order")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter value: "))
        c1.insert_begin(data)
        print("Successfully inserted at beginning")

    elif choice == 2:
        data = int(input("Enter value: "))
        c1.insert_end(data)
        print("Successfully inserted at end")

    elif choice == 3:
        data = int(input("Enter value: "))
        pos = int(input("Enter position: "))
        c1.insert_position(data, pos)

    elif choice == 4:
        c1.delete_begin()

    elif choice == 5:
        c1.delete_end()

    elif choice == 6:
        data = int(input("Enter value to delete: "))
        c1.delete_value(data)

    elif choice == 7:
        data = int(input("Enter value to search: "))
        c1.search(data)

    elif choice == 8:
        c1.count()

    elif choice == 9:
        c1.reverse()

    elif choice == 10:
        c1.display()

    elif choice == 11:
        c1.display_reverse()

    elif choice == 12:
        print("Exit program")
        break

    else:
        print("Invalid choice")
