import json as js
from pathlib import Path
import os as o
import time as ti

USERS_FILE = Path(__file__).parent.parent / "data" / "users_information.json"


def clear_screen():
    if o.name == "nt":
        o.system("cls")
    else:
        o.system("clear")


def Login(username=None, password=None):
    with open(USERS_FILE, "r", encoding="utf-8-sig") as use:
        readed_information = js.load(use)

    wrong_attempts = 0

    while wrong_attempts < 3:
        if not username:
            username = input("Enter your username: ").strip()
        if not password:
            password = input("Enter your password: ").strip()

        for user_entry in readed_information:
            for user_id, user_data in user_entry.items():
                if user_data["username"] == username and user_data["password"] == password:
                    clear_screen()
                    print(f"Welcome back, {username}! Logged in successfully.")
                    return user_id, username

        wrong_attempts += 1
        print(f"Wrong username or password! (Attempt {wrong_attempts} of 3)")

        if wrong_attempts < 3:
            username = input("Please re-enter your username: ").strip()
            password = input("Please re-enter your password: ").strip()

    print("You reached the maximum number of login attempts. Please try again later.")
    ti.sleep(2)
    return None, None


if __name__ == "__main__":
    Login()
