class Stack:
    def __init__(self):
        self.stack = []

    def push(self):
        element = int(input("Enter element: "))
        self.stack.append(element)
        print(element, "pushed into stack")

    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Popped element:", self.stack.pop())

    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Top element:", self.stack[-1])

    def display(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Stack:", self.stack)


s = Stack()

while True:
    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        s.push()
    elif choice == 2:
        s.pop()
    elif choice == 3:
        s.peek()
    elif choice == 4:
        s.display()
    elif choice == 5:
        print("Program ended")
        break
    else:
        print("Invalid choice")
