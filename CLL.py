
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def count(self):
        if self.head is None:
            return 0

        total = 1
        temp = self.head.next

        while temp != self.head:
            total += 1
            temp = temp.next

        return total

    def insert_beginning(self):
        data = int(input("Enter element: "))
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            new_node.next = self.head
            temp.next = new_node
            self.head = new_node

        print("Element inserted")

    def insert_end(self):
        data = int(input("Enter element: "))
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            temp.next = new_node
            new_node.next = self.head

        print("Element inserted")

    def insert_specific(self):
        pos = int(input("Enter position: "))
        n = self.count()

        if pos < 1 or pos > n + 1:
            print("Invalid position")
            return

        data = int(input("Enter element: "))
        new_node = Node(data)

        if pos == 1:
            if self.head is None:
                self.head = new_node
                new_node.next = self.head
            else:
                temp = self.head

                while temp.next != self.head:
                    temp = temp.next

                new_node.next = self.head
                temp.next = new_node
                self.head = new_node
        else:
            temp = self.head

            for i in range(1, pos - 1):
                temp = temp.next

            new_node.next = temp.next
            temp.next = new_node

        print("Element inserted")

    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
        else:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            self.head = self.head.next
            temp.next = self.head

        print("First node deleted")

    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
        else:
            temp = self.head

            while temp.next.next != self.head:
                temp = temp.next

            temp.next = self.head

        print("Last node deleted")

    def delete_specific(self):
        if self.head is None:
            print("List is empty")
            return

        pos = int(input("Enter position to delete: "))
        n = self.count()

        if pos < 1 or pos > n:
            print("Invalid position")
            return

        if pos == 1:
            self.delete_beginning()
        else:
            temp = self.head

            for i in range(1, pos - 1):
                temp = temp.next

            deleted = temp.next
            temp.next = deleted.next
            print("Deleted element:", deleted.data)

    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        print("Circular Linked List:", end=" ")

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(back to head)")

    def reverse(self):
        if self.head is None or self.head.next == self.head:
            print("List reversed")
            return

        prev = self.head
        curr = self.head.next

        while curr != self.head:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        self.head.next = prev
        self.head = prev

        print("List reversed")

    def search(self):
        if self.head is None:
            print("List is empty")
            return

        key = int(input("Enter element to search: "))
        temp = self.head
        pos = 1

        while True:
            if temp.data == key:
                print("Element found at position:", pos)
                return

            temp = temp.next
            pos += 1

            if temp == self.head:
                break

        print("Element not found")


cll = CircularLinkedList()

while True:
    print("\n--- CIRCULAR LINKED LIST MENU ---")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Specific Position")
    print("4. Delete from Beginning")
    print("5. Delete from End")
    print("6. Delete from Specific Position")
    print("7. Display")
    print("8. Count Nodes")
    print("9. Reverse")
    print("10. Search")
    print("11. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter a valid number")
        continue

    if choice == 1:
        cll.insert_beginning()
    elif choice == 2:
        cll.insert_end()
    elif choice == 3:
        cll.insert_specific()
    elif choice == 4:
        cll.delete_beginning()
    elif choice == 5:
        cll.delete_end()
    elif choice == 6:
        cll.delete_specific()
    elif choice == 7:
        cll.display()
    elif choice == 8:
        print("Total nodes:", cll.count())
    elif choice == 9:
        cll.reverse()
    elif choice == 10:
        cll.search()
    elif choice == 11:
        print("Program ended")
        break
    else:
        print("Invalid choice")
