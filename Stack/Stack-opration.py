#Stack Oprations using list and class

class Stack:
    def __init__(self):
        self.stack = []
        
    #insert
    def push(self):
        val= int(input("Enter element to push: "))
        self.stack.append(val)
        print(val, "Insert into stack")
        
    #delete
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty!")
        else:
            print("Popped element:", self.stack.pop())
            
    #selected Value display
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty!")
        else:
            print("Top element:", self.stack[-1])

    def display(self):
        if len(self.stack) == 0:
            print("Stack is empty!")
        else:
            print("Stack elements:", self.stack[::-1])


s1 = Stack()

while True:
    print("\n===== STACK OPERATIONS =====")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        s1.push()
    elif choice == 2:
        s1.pop()
    elif choice == 3:
        s1.peek()
    elif choice == 4:
        s1.display()
    elif choice == 5:
        print("Program Exited.")
        break
    else:
        print("Invalid choice!")
