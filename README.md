# Palindrome Checker Using Deque

**Micro Project No. 50 | Data Structures | Python**

A menu-driven Python application that checks whether a word or sentence is a palindrome using a manually implemented double-ended queue (deque).

## 1. What is a palindrome?

A palindrome is a word, number, or phrase that reads the same forward and backward.

Examples:
- `madam` — palindrome
- `level` — palindrome
- `hello` — not a palindrome

The checker ignores letter case, spaces, and punctuation. It considers only letters and digits.

## 2. Data structures used

### Deque (Double-Ended Queue)
A deque is a linear data structure in which elements can be inserted and deleted at both ends:
- Front insertion and deletion
- Rear insertion and deletion

### Doubly Linked List
The deque in this project is implemented manually using a doubly linked list. Each node stores:
- `data`: the character
- `prev`: reference to the previous node
- `next`: reference to the next node

The deque maintains `front` and `rear` references so both ends can be accessed directly. No Python built-in deque is used.

## 3. How palindrome checking works

1. Read the input string.
2. Convert letters to lowercase and ignore spaces and punctuation.
3. Insert each remaining character at the rear of the deque.
4. Compare and remove the front and rear characters.
5. If every pair matches, the input is a palindrome. If any pair differs, it is not.

## 4. Features / menu operations

1. Check a palindrome
2. Insert a character at the front
3. Insert a character at the rear
4. Delete a character from the front
5. Delete a character from the rear
6. Display the deque
7. Exit

The program validates menu choices, character input, and empty input.

## 5. Requirements

- Python 3.8 or later
- No external packages required

## 6. How to run

Open a terminal in this project folder and run:

```bash
python3 main.py
```

## 7. Test cases

| Input | Expected result |
|---|---|
| `madam` | Palindrome |
| `level` | Palindrome |
| `hello` | Not a palindrome |
| `A man, a plan, a canal: Panama` | Palindrome |
| `12321` | Palindrome |
| `Was it a car or a cat I saw?` | Palindrome |
| Empty input | Invalid input |

Run the automated tests with:

```bash
python3 -m unittest -v
```

## 8. Time and space complexity

Let `n` be the number of characters after normalization.

- Building the deque: **O(n)** time
- Comparing both ends: **O(n)** time
- Total palindrome check: **O(n)** time
- Space: **O(n)** for the linked-list nodes

Each insertion or deletion at either end takes **O(1)** time.

## 9. Project structure

```text
palindrome_checker_using_deque/
├── main.py
├── test_main.py
├── README.md
└── .gitignore
```

## 10. Author

Add your name, class, roll number, and GitHub profile here before submission.
