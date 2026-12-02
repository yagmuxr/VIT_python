#✅ Project 6: Mini Library Management System
#Practice dictionaries, sets, loops, and string methods.

#Library dictionary:

#library = {
#    "Python101": "Available",
#    "DataScience": "Available",
#    "Algorithms": "Available"
#}
#Menu options:

#1 - Add Book
#2 - Borrow Book
#3 - Return Book
#4 - View All Books
#5 - Exit
#Features:

#Add new book (Available)
#Borrow → Borrowed
#Return → Available
#Show all books + statistics
#Exit
#👉 Extra:

#Make book names case-insensitive (lower()).
#Track borrowed books in a set.
#Prevent adding duplicate books.

print("Welcome to the Mini Library Management System!")

library = {
    "python101": "Available",
    "datascience": "Available",
    "algorithms": "Not Available"
}
borrowed_books = {"algorithms"}

while True:
    print("Menu options:")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")

    choice = input("Please select an option (1-5): ")

    if choice == "1":
        new_book = input("Enter the name of the book you want to add: ").strip().lower()
        if new_book in library:
            print(f"{new_book} already exists in the library.")
        else:
            library[new_book] = "Available"
            print(f"{new_book} has been added to the library.")
    elif choice == "2":
        borrow_book = input("Enter the name of the book you want to borrow: ").strip().lower()
        if borrow_book in library and library[borrow_book] == "Available":
            library[borrow_book] = "Not Available"
            borrowed_books.add(borrow_book)
            print(f"You have borrowed {borrow_book}.")
        else:
            print(f"{borrow_book} is not available for borrowing.")
    elif choice == "3":
        return_book = input("Enter the name of the book you want to return: ").strip().lower()
        if return_book in library and library[return_book] == "Not Available":
            library[return_book] = "Available"
            borrowed_books.discard(return_book)
            print(f"You have returned {return_book}.")
        else:
            print(f"{return_book} was not borrowed or does not exist in the library.")
    elif choice == "4":
        print("Library Books:")
        for book, status in library.items():
            print(f"{book}: {status}")
        available_count = sum(status == "Available" for status in library.values())
        print(f"Statistics: {available_count} available, {len(borrowed_books)} borrowed, {len(library)} total.")
    elif choice == "5":
        print("Exiting the Mini Library Management System. Goodbye!")
        break
    else:
        print("Invalid option. Please select a valid option (1-5).")     