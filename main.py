import os

from src.users.authintication import Login
from src.users.register import register
from src.books.view_books_information import view_books
from src.books.read_book import read_book, load_activity
from src.books.add_book import add_book
from src.books.update_books_information import update_book
from src.books.delete_books_information import delete_book
from src.books.add_notes import add_note, view_notes


def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def main_menu(user_id, username):
    while True:
        clear_screen()
        print(f"=== Main Menu (Welcome {username}) ===")
        print("1. View My Books")
        print("2. Read a Book")
        print("3. Add a Book")
        print("4. Update a Book")
        print("5. Delete a Book")
        print("6. Add a Note")
        print("7. View My Notes")
        print("8. My Reading Activity")
        print("9. Logout")

        choice = input("\nChoose (1 - 9): ").strip()

        if choice == "1":
            view_books(user_id)

        elif choice == "2":
            read_book(user_id)

        elif choice == "3":
            title = input("Title: ")
            author = input("Author: ")
            language = input("Language: ")
            isbn = input("ISBN: ")
            release_date = input("Release Date: ")
            subjects = input("Subjects (separated by commas): ").split(",")
            add_book(title, author, language, isbn, release_date, subjects)

        elif choice == "4":
            title = input("Enter book title to update: ")
            update_book(user_id, title)

        elif choice == "5":
            title = input("Enter book title to delete: ")
            delete_book(user_id, title)

        elif choice == "6":
            add_note(user_id)

        elif choice == "7":
            view_notes(user_id)

        elif choice == "8":
            activity = load_activity()
            records = activity.get(str(user_id), [])
            if not records:
                print("No reading activity yet.")
            else:
                for item in records:
                    print(f"- {item['book_title']} | Page {item['last_page']} | {item['last_read_time']}")

        elif choice == "9":
            break

        else:
            print("Wrong choice! Please choose from 1 to 9.")

        input("\nPress Enter to continue...")


def start():
    while True:
        clear_screen()
        print("=== Personal Book Collection ===")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("\nChoose (1 - 3): ").strip()

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")
            user_id, name = Login(username, password)
            if user_id:
                main_menu(user_id, name)

        elif choice == "2":
            username = input("Username: ")
            email = input("Email: ")
            password = input("Password: ")
            user_id, name = register(email, password, username)
            if user_id:
                main_menu(user_id, name)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Wrong choice!")
            input("\nPress Enter to continue...")



start()
