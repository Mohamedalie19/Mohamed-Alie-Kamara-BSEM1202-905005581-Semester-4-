import asyncio
from typing import List, Dict

# DATA
books: List[Dict] = [
    {"id": 1, "title": "Python Basics", "available": True},
    {"id": 2, "title": "Async Programming", "available": True},
    {"id": 3, "title": "Web Development", "available": True},
    {"id": 4, "title": "Data Science", "available": True},
    {"id": 5, "title": "Machine Learning", "available": True}
]

next_book_id = 6

# ADD BOOK FUNCTION
async def add_book(title: str) -> str:
    global next_book_id
    await asyncio.sleep(0.5)  
    
    new_book = {"id": next_book_id, "title": title, "available": True}
    books.append(new_book)
    next_book_id += 1
    
    return f" Book '{title}' added successfully (ID: {new_book['id']})"

# VIEW BOOKS FUNCTION
async def view_books() -> str:
    await asyncio.sleep(0.5)
    
    if not books:
        return "No books in the library."
    
    book_list = "\n"
    for book in books:
        status = "Available" if book["available"] else " Borrowed"
        book_list += f" ID: {book['id']} | {book['title']} | {status}\n"
    
    return f" Library Books:{book_list}"

# BORROW FUNCTION
async def borrow_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(1)  # simulate delay

    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return f" User {user_id} borrowed '{book['title']}'"
            else:
                return f" User {user_id}: Book not available"

    return f" User {user_id}: Book not found"

# RETURN FUNCTION
async def return_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(1)

    for book in books:
        if book["id"] == book_id:
            book["available"] = True
            return f" User {user_id} returned '{book['title']}'"

    return f" User {user_id}: Book not found"

# DISPLAY MENU
def display_menu():
    print("\n" + "="*50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("="*50)
    print("1. View all books")
    print("2. Add a new book")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Exit")
    print("="*50)

# INTERACTIVE MENU
async def interactive_menu():
    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()
        
        if choice == "1":
            result = await view_books()
            print(result)
        
        elif choice == "2":
            title = input("Enter book title: ").strip()
            if title:
                result = await add_book(title)
                print(result)
            else:
                print("Please enter a valid book title.")
        
        elif choice == "3":
            try:
                user_id = int(input("Enter user ID: "))
                book_id = int(input("Enter book ID to borrow: "))
                result = await borrow_book(user_id, book_id)
                print(result)
            except ValueError:
                print("Please enter valid numbers for user ID and book ID.")
        
        elif choice == "4":
            try:
                user_id = int(input("Enter user ID: "))
                book_id = int(input("Enter book ID to return: "))
                result = await return_book(user_id, book_id)
                print(result)
            except ValueError:
                print("Please enter valid numbers for user ID and book ID.")
        
        elif choice == "5":
            print("\nThank you for using the Library Management System!")
            break
        
        else:
            print("Invalid option. Please select 1-5.")

# RUN PROGRAM
if __name__ == "__main__":
    asyncio.run(interactive_menu())