import json as js
import os as o
import time as ti
from pathlib import Path

USERS_FILE = Path(__file__).parent.parent / "data" / "users_information.json"


def clear_screen():
    if o.name == "nt":
        o.system("cls")
    else:
        o.system("clear")


def register(email, password, username):
    with open(USERS_FILE, "r", encoding="utf-8-sig") as re:
        current_information = js.load(re)

    clear_screen()
    print("Please wait while we check your details...")
    ti.sleep(1)

    while True:
        email_taken = any(
            user_data["email"] == email
            for item in current_information
            for user_data in item.values()
        )
        username_taken = any(
            user_data["username"] == username
            for item in current_information
            for user_data in item.values()
        )

        if email_taken and username_taken:
            clear_screen()
            print("Both email and username are already registered. Please enter new ones.")
            email = input("Please enter a new email: ").strip()
            username = input("Please enter a new username: ").strip()
        elif email_taken:
            clear_screen()
            print("This email is already registered. Please enter a new one.")
            email = input("Please enter a new email: ").strip()
        elif username_taken:
            clear_screen()
            print("This username is already taken. Please enter a new one.")
            username = input("Please enter a new username: ").strip()
        else:
            new_id = str(len(current_information) + 1)
            new_user = {
                new_id: {
                    "username": username,
                    "email": email,
                    "password": password,
                }
            }
            current_information.append(new_user)
            with open(USERS_FILE, "w", encoding="utf-8-sig") as new_information:
                js.dump(current_information, new_information, indent=4)
            print("Account registered successfully!")
            return new_id, username

