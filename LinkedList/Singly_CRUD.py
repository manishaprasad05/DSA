#Singly Linkedlist with insert,display,delete,exit
#if else menu-driven
# Singly Linked List with count nodes

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SLL:
    def __init__(self):
        self.head = None
        
    #Count Nodes
    def count(self):
        count=0
        temp=self.head
        while temp is not None:
            count=count+1
            temp=temp.next
        print("count nodes:",count)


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

    # Display
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp is not None:
            print(temp.data)
            temp = temp.next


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
    print("2. Display")
    print("3. Delete")
    print("4. count")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        s1.insert(data)
        print("Data inserted successfully")

    elif choice == 2:
        s1.display()

    elif choice == 3:
        data = int(input("Enter data to delete: "))
        s1.delete(data)
        
    elif choice == 4:
        s1.count()

    elif choice == 5:
        print("Program exited")
        break

    else:
        print("Invalid choice")
