import os
import json
from datetime import datetime

try:
    from view_books_information import view_books, clear_screen
except ImportError:
    from src.books.view_books_information import view_books, clear_screen

BOOKS_CONTENT_FOLDER = os.path.join(os.path.dirname(__file__), "..", "data", "books content")
ACTIVITY_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "activity_books.json")


def load_activity():
    if not os.path.exists(ACTIVITY_FILE):
        return {}

    with open(ACTIVITY_FILE, "r", encoding="utf-8") as activity_file:
        return json.load(activity_file)


def save_activity(user_id, book_title, current_page, line_index):
    activity = load_activity()
    user_key = str(user_id)

    if user_key not in activity:
        activity[user_key] = []

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    book_found = False
    for record in activity[user_key]:
        if record["book_title"] == book_title:
            record["last_read_time"] = current_time
            record["last_page"] = current_page
            record["last_line_index"] = line_index
            book_found = True
            break

    if not book_found:
        activity[user_key].append(
            {
                "book_title": book_title,
                "last_read_time": current_time,
                "last_page": current_page,
                "last_line_index": line_index,
            }
        )

    with open(ACTIVITY_FILE, "w", encoding="utf-8") as activity_file:
        json.dump(activity, activity_file, ensure_ascii=False, indent=2)


def get_saved_progress(user_id, book_title):
    activity = load_activity()
    user_key = str(user_id)

    if user_key not in activity:
        return None

    for record in activity[user_key]:
        if record["book_title"] == book_title:
            return record

    return None


def get_book_content(book_title):
    for file_name in os.listdir(BOOKS_CONTENT_FOLDER):
        if file_name.endswith(".json"):
            file_path = os.path.join(BOOKS_CONTENT_FOLDER, file_name)
            with open(file_path, "r", encoding="utf-8") as book_file:
                book_data = json.load(book_file)

            if book_data["title"] == book_title:
                return book_data["content"]

    return None


def merge_related_lines(lines):
    merged_lines = []
    current_group = []

    for line in lines:
        if line == "":
            if current_group:
                merged_lines.append(" ".join(current_group))
                current_group = []
        else:
            current_group.append(line)

    if current_group:
        merged_lines.append(" ".join(current_group))

    return merged_lines


def show_book_pages(user_id, book_title, lines, start=0):
    merged_lines = merge_related_lines(lines)

    lines_per_page = 20
    total_pages = (len(merged_lines) + lines_per_page - 1) // lines_per_page

    if start >= len(merged_lines):
        start = 0

    while True:
        clear_screen()

        current_page = (start // lines_per_page) + 1

        save_activity(user_id, book_title, current_page, start)

        page_lines = merged_lines[start : start + lines_per_page]

        print("=" * 60)
        print(f"Book: {book_title}")
        print("=" * 60)
        print()

        for line in page_lines:
            print(line)

        print()
        print("-" * 60)
        print(f"Page {current_page} of {total_pages}")

        choice = input("\nPress Enter for next, 'b' to go back, or 'q' to exit: ").strip().lower()

        if choice == "b":
            if start == 0:
                print("\nThere are no previous pages!")
                break
            start -= lines_per_page

        elif choice == "q":
            print(f"\nProgress saved at page {current_page}. Closed the book.")
            break

        else:
            if start + lines_per_page >= len(merged_lines):
                print("\nYou finished reading this book!")
                break
            start += lines_per_page


def read_book(user_id=None):
    books = view_books(user_id)

    if len(books) == 0:
        return

    while True:
        answer = input(f"\nEnter the number of the book you want to read (1 - {len(books)}), or 'q' to cancel: ").strip().lower()

        if answer == "q":
            print("Cancelled.")
            return

        if answer.isdigit():
            book_number = int(answer)
            if 1 <= book_number <= len(books):
                selected_book = books[book_number - 1]
                break

        print(f"Please enter a valid number between 1 and {len(books)}.")

    book_title = selected_book["title"]
    lines = get_book_content(book_title)

    if lines is None:
        print(f"\nSorry, content for '{book_title}' was not found!")
        return

    start = 0
    saved = get_saved_progress(user_id, book_title)

    if saved is not None:
        print(f"\nYou last read this book on {saved['last_read_time']} and stopped at page {saved['last_page']}.")
        resume = input("Do you want to continue from where you stopped? (y/n): ").strip().lower()
        if resume == "y":
            start = saved["last_line_index"]

    show_book_pages(user_id, book_title, lines, start=start)



