class Node:
    """A node in a doubly linked list."""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Deque:
    """A deque implemented manually using a doubly linked list."""
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def insert_front(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            new_node.next = self.front
            self.front.prev = new_node
            self.front = new_node
        self.size += 1

    def insert_rear(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            new_node.prev = self.rear
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def delete_front(self):
        if self.is_empty():
            return None
        removed = self.front.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.front.prev = None
        self.size -= 1
        return removed

    def delete_rear(self):
        if self.is_empty():
            return None
        removed = self.rear.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.rear = self.rear.prev
            self.rear.next = None
        self.size -= 1
        return removed

    def display(self):
        if self.is_empty():
            return []
        result = []
        current = self.front
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def is_palindrome(self):
        """Compare and remove characters from both ends."""
        while self.size > 1:
            if self.delete_front() != self.delete_rear():
                return False
        return True


def check_palindrome(text):
    """Check letters/digits only, ignoring case and spaces/punctuation."""
    cleaned = [char.lower() for char in text if char.isalnum()]
    if not cleaned:
        return False

    deque = Deque()
    for char in cleaned:
        deque.insert_rear(char)
    return deque.is_palindrome()


def main():
    deque = Deque()
    while True:
        print("\n===== PALINDROME CHECKER USING DEQUE =====")
        print("1. Check a palindrome")
        print("2. Insert a character at the front")
        print("3. Insert a character at the rear")
        print("4. Delete a character from the front")
        print("5. Delete a character from the rear")
        print("6. Display deque")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            value = input("Enter a word or sentence: ")
            if not value.strip():
                print("Invalid input: please enter some text.")
            elif check_palindrome(value):
                print("Result: It is a palindrome.")
            else:
                print("Result: It is not a palindrome.")

        elif choice == "2":
            value = input("Enter one character: ")
            if len(value) != 1:
                print("Please enter exactly one character.")
            else:
                deque.insert_front(value)
                print("Character inserted at the front.")

        elif choice == "3":
            value = input("Enter one character: ")
            if len(value) != 1:
                print("Please enter exactly one character.")
            else:
                deque.insert_rear(value)
                print("Character inserted at the rear.")

        elif choice == "4":
            removed = deque.delete_front()
            print("Deque is empty." if removed is None else f"Deleted: {removed}")

        elif choice == "5":
            removed = deque.delete_rear()
            print("Deque is empty." if removed is None else f"Deleted: {removed}")

        elif choice == "6":
            print("Deque:", " <-> ".join(deque.display()) if not deque.is_empty() else "Empty")

        elif choice == "7":
            print("Thank you for using the Palindrome Checker!")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 7.")


if __name__ == "__main__":
    main()
