import os
import json
from datetime import datetime

try:
    from view_books_information import view_books, clear_screen
    from read_book import get_book_content, merge_related_lines
except ImportError:
    from src.books.view_books_information import view_books, clear_screen
    from src.books.read_book import get_book_content, merge_related_lines

NOTES_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "books_notes.json")


def load_notes():
    if not os.path.exists(NOTES_FILE):
        return {}

    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_note(user_id, book_title, line_number, line_text, note_text):
    notes = load_notes()
    user_key = str(user_id)

    if user_key not in notes:
        notes[user_key] = []

    notes[user_key].append(
        {
            "book_title": book_title,
            "line_number": line_number,
            "line_text": line_text,
            "note": note_text,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    )

    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)


def add_note(user_id=None):
    books = view_books(user_id)
    if len(books) == 0:
        return

    while True:
        answer = input(f"\nEnter the book number (1 - {len(books)}), or 'q' to cancel: ").strip().lower()
        if answer == "q":
            return
        if answer.isdigit() and 1 <= int(answer) <= len(books):
            book_title = books[int(answer) - 1]["title"]
            break
        print(f"Please enter a number between 1 and {len(books)}.")

    lines = get_book_content(book_title)
    if lines is None:
        print(f"\nSorry, content for '{book_title}' was not found!")
        return

    paragraphs = merge_related_lines(lines)
    lines_per_page = 20
    start = 0

    while True:
        clear_screen()
        page_lines = paragraphs[start : start + lines_per_page]

        print("=" * 60)
        print(f"Book: {book_title}")
        print("=" * 60)
        print()

        for number, line in enumerate(page_lines, start=start + 1):
            print(f"[{number}] {line}")

        print("\n" + "-" * 60)
        choice = input("Press Enter for next, 'b' to go back, 'n' to add a note, or 'q' to exit: ").strip().lower()

        if choice == "n":
            line_input = input(f"Enter the line/paragraph number (1 - {len(paragraphs)}): ").strip()
            if line_input.isdigit() and 1 <= int(line_input) <= len(paragraphs):
                line_num = int(line_input)
                note_text = input("Write your note: ").strip()
                if note_text:
                    save_note(user_id, book_title, line_num, paragraphs[line_num - 1], note_text)
                    print(f"\nNote saved for line [{line_num}]!")
                else:
                    print("\nNote cannot be empty.")
            else:
                print("\nInvalid line number.")

            input("\nPress Enter to continue...")

        elif choice == "b":
            if start == 0:
                print("\nThere are no previous pages!")
                break
            start -= lines_per_page

        elif choice == "q":
            break

        else:
            if start + lines_per_page >= len(paragraphs):
                print("\nYou reached the end of this book!")
                break
            start += lines_per_page


def view_notes(user_id=None):
    notes = load_notes()
    user_notes = notes.get(str(user_id), [])

    if len(user_notes) == 0:
        print("You don't have any notes yet.")
        return

    for i, item in enumerate(user_notes, start=1):
        print(f"\nNote {i}")
        print(f"Book : {item['book_title']}")
        print(f"Line : [{item['line_number']}] {item['line_text'][:80]}")
        print(f"Note : {item['note']}")
        print(f"Date : {item['created_at']}")

