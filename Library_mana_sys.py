# Initial list with 5 books
books = ["Python", "Data Science", "Machine Learning", "Statistics", "AI"]

# Function to show available books
def available_books():
    print("\nAvailable Books:")
    for book in books:
        print(book)

# Function to add a book
def add_book():
    new_book = input("Enter book name to add: ")
    books.append(new_book)
    print("Book added successfully")

# Function to issue a book
def issue_book():
    name = input("Enter book name to issue: ")
    if name in books:
        books.remove(name)
        print("Book issued successfully")
    else:
        print("Book not available")

# Function to return a book
def return_book():
    name = input("Enter book name to return: ")
    books.append(name)
    print("Book returned successfully")

# Main program
while True:
    print("\n--- Library Menu ---")
    print("1. Available Books")
    print("2. Add Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        available_books()
    elif choice == 2:
        add_book()
    elif choice == 3:
        issue_book()
    elif choice == 4:
        return_book()
    elif choice == 5:
        print("Exiting program")
        break
    else:
        print("Invalid choice")
