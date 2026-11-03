#
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class SLL:
    def __init__(self):
        self.head=None
        
    #Insert Beginning
    def insertBegin(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
        
    #Insert Last
        def insertLast(self,data):
            new_node=Node(data)
            
        if self.head is None:
            self.head=new_node
            return
        temp=self.head

        while temp.next is not None:
            temp=temp.next
        temp.next=new_node
    

s1=SLL()
    
while True:
    print("\n1. Insert Begin:")
    print("2. Insert Last:")
    print("3. Display")
    print("4. Delete")
    print("5. Exit")

    choice= int(input("Enter your Choice:"))
    if choice==1:
        data= int(input("Enter Begin Number:"))
        s1.insertBegin(data)
        print("Insert successfully")

    elif choice==2:
        data= int(input("Enter Last Number:"))
        s1.insertLast(data)
        print("Insert successfully")
        
    elif choice==3:
        s1.display()
        print("Data display")
        
    elif choice==4:
        data= int(input("Enter Delete Number:"))
        
    elif choice==5:
        print("Exit Program")
        break
    else:
        print("invalid")
    
