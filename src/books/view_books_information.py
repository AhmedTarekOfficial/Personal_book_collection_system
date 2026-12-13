import os
import json

COLLECTION_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "person_collectingbooks.json")


def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def view_books(user_id=None):
    with open(COLLECTION_FILE, "r", encoding="utf-8") as books_file:
        information_books = json.load(books_file)

    if user_id not in information_books or len(information_books[user_id]) == 0:
        print("You don't have any collected books yet!")
        return []

    books = information_books[user_id]
    books_per_page = 2
    start = 0

    while True:
        clear_screen()

        current_books = books[start : start + books_per_page]

        for number, book in enumerate(current_books, start=start + 1):
            print(
                f"\nBook {number}\n"
                f"ISBN     : {book['isbn']}\n"
                f"Title    : {book['title']}\n"
                f"Author   : {book['author']}\n"
                f"Language : {book['language']}"
            )

        print(f"\nShowing books {start + 1} to {start + len(current_books)} of {len(books)}")

        choice = input("\nPress Enter for next, 'b' to go back, or 'q' to stop: ").strip().lower()

        if choice == "b":
            if start == 0:
                print("\nThere are no previous books!")
                break
            start -= books_per_page

        elif choice == "q":
            break

        else:
            if start + books_per_page >= len(books):
                print("\nYou reached the end of your books!")
                break
            start += books_per_page

    return books

