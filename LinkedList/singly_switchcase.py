#Singly Linkedlist with switchcase using while loop
#Node: data,next,head
#insert,insert at specific position,display,delete

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SLL:
    def __init__(self):
        self.head = None

    # Insert
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node
        
    # 3. Insert at specific position
    def insert_position(self, data, position):
        new_node = Node(data)

        # Insert at first position
        if position == 1:
            new_node.next = self.head
            self.head = new_node
            print(data, "inserted at position", position)
            return

        temp = self.head

    # Display
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Delete
    def delete(self, data):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == data:
            self.head = self.head.next
            print("Data deleted")
            return

        temp = self.head

        while temp.next is not None:
            if temp.next.data == data:
                temp.next = temp.next.next
                print("Data deleted")
                return

            temp = temp.next

        print("Data not found")


s1 = SLL()

while True:
    print("\n1. Insert")
    print("2. Insert at position")
    print("3. Display")
    print("4. Delete")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        s1.insert(data)
        print("Data inserted successfully")
        
    if choice == 2:
        data = int(input("Enter data: "))
        s1.insert_position(data)
        print("Data inserted successfully")

    elif choice == 3:
        s1.display()

    elif choice == 4:
        data = int(input("Enter data to delete: "))
        s1.delete(data)

    elif choice == 5:
        print("Program exited")
        break

    else:
        print("Invalid choice!")
