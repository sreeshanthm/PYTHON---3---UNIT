books = ["Python", "Java", "C++"]

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. View Available Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number!")
        continue

    if choice == 1:
        print("Available Books:")
        for b in books:
            print("-", b)

    elif choice == 2:
        book = input("Enter book name to borrow: ")
        found = False

        for b in books:
            if b.lower() == book.lower():
                books.remove(b)
                print("Book borrowed successfully!")
                found = True
                break

        if not found:
            print("Book not available")

    elif choice == 3:
        book = input("Enter book name to return: ")

        # prevent duplicate
        if book not in books:
            books.append(book)
            print("Book returned successfully!")
        else:
            print("Book already in library")

    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")