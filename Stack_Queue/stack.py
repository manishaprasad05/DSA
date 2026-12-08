#Stack operation using class and without list(do not use linkedlist)

class Stack:
    def __init__(self):
        self.top = -1
        self.size = 5
        self.a = [None] * self.size

    def push(self):
        if self.top == self.size - 1:
            print("Stack Overflow!")
        else:
            val = int(input("Enter element: "))
            self.top += 1
            self.a[self.top] = val
            print(val, "Insert into stack")

    def pop(self):
        if self.top == -1:
            print("Stack Underflow!")
        else:
            print("Popped element:", self.a[self.top])
            self.a[self.top] = None
            self.top -= 1

    def peek(self):
        if self.top == -1:
            print("Stack is empty!")
        else:
            print("Top element:", self.a[self.top])

    def display(self):
        if self.top == -1:
            print("Stack is empty!")
        else:
            print("Stack elements (top to bottom):")
            for i in range(self.top, -1, -1):
                print(self.a[i])

s1 = Stack()

while True:
    print("\n--- STACK OPERATIONS ---")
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
