
import random
import string

FILE_NAME = "passwords.txt"


# تولید پسورد قوی
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%&*"
    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


# افزودن پسورد
def add_password():
    site = input("Site: ")
    username = input("Username: ")

    choice = input("Generate password? (y/n): ")

    if choice == "y":
        password = generate_password()
        print("Generated password:", password)
    else:
        password = input("Enter password: ")

    with open(FILE_NAME, "a") as file:
        file.write(site + " | " + username + " | " + password + "\n")

    print(":white_check_mark: Password saved.\n")


# نمایش پسوردها
def show_passwords():

    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

        if not lines:
            print("No passwords saved.\n")
            return

        for i, line in enumerate(lines, start=1):
            print(i, "-", line.strip())

    except FileNotFoundError:
        print("No password file found.\n")


# جستجو
def search_password():

    keyword = input("Enter site name: ")

    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

        found = False

        for line in lines:
            if keyword.lower() in line.lower():
                print("Found:", line.strip())
                found = True

        if not found:
            print("Nothing found.\n")

    except FileNotFoundError:
        print("File does not exist.\n")
# حذف پسورد
def delete_password():

    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

        if not lines:
            print("File is empty.\n")
            return

        for i, line in enumerate(lines, start=1):
            print(i, "-", line.strip())

        number = int(input("Enter number to delete: "))

        if number < 1 or number > len(lines):
            print("Invalid number.\n")
            return

        lines.pop(number - 1)

        with open(FILE_NAME, "w") as file:
            file.writelines(lines)

        print(":white_check_mark: Deleted successfully.\n")

    except FileNotFoundError:
        print("No file found.\n")


# منوی اصلی
while True:

    print("====== Password Manager ======")
    print("1. Add Password")
    print("2. Show Passwords")
    print("3. Search")
    print("4. Delete")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_password()

    elif choice == "2":
        show_passwords()

    elif choice == "3":
        search_password()

    elif choice == "4":
        delete_password()

    elif choice == "5":
        print("Goodbye :wave:")
        break

    else:
        print("Invalid choice.\n")
