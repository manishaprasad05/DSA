#Doubly LinkedList
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
        
class DLL:
    def __init__(self):
        self.head=None
    #insert
    def insert_begin(self,data):
        new_node=Node(data)
        
        if self.head is not None:
            new_node.next=self.head
            self.head.prev=new_node
        self.head=new_node

    def insert_end(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
            return
        
        temp=self.head
    
        while temp.next is not None:
            temp=temp.next
        temp.next=new_node
        new_node.prev=temp
       
    def insert_position(self,data,position):
        new_node=Node(data)
        if position<1:
            print("invalid")
            return

        if position==1:
            self.insert_begin(data)
            return
        temp=self.head

        for i in range(1,position-1):
            temp=temp.next
            
        new_node.next=temp.next
        new_node.prev=temp

        if temp.next is not None:
            temp.next.prev=new_node
        temp.next=new_node
        print("Insert successfully")
        
            
    
    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data,end="<->")
            temp=temp.next
        print("None")
        
d1 = DLL()
while True:
    print("\n1.Insert Begin")
    print("2.Insert End")
    print("3.Insert Specific Position")
    print("4.Display")
    print("5.Delete Begin")
    print("6.Delete End")
    print("7.Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        data=int(input("Insert at Begin =>"))
        d1.insert_begin(data)
        print("Insert Successfully")
        
    elif choice == 2:
        data=int(input("Insert at End =>"))
        d1.insert_end(data)
        
    elif choice == 3:
        
        data = int(input("Enter Data => "))
        position = int(input("Enter Position => "))
        d1.insert_position(data, position)
        
    elif choice == 4:
       d1.display()
       
    elif choice == 5:
        data=int(input("Delete at Begin =>"))
        
    elif choice == 6:
        data=int(input("Delete at End =>"))
        
    elif choice == 7:
        print("Program Exited..")
        break
    else:
        print("Invalid Choice!")
