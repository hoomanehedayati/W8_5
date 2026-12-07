
import hashlib

CREDENTIALS_FILE = "credentials.txt"


def register(username, password):
    password = hashlib.md5(password.encode()).hexdigest()

    with open(CREDENTIALS_FILE, "a") as file:
        file.write(f"0;{username};{password}\n")


def login(username, password):
    password = hashlib.md5(password.encode()).hexdigest()

    with open(CREDENTIALS_FILE, "r") as file:
        for line in file:
            data = line.strip().split(";")

            if data[1] == username and data[2] == password:
                return True

    return False


def viewProfile(username):
    with open(CREDENTIALS_FILE, "r") as file:
        for line in file:
            data = line.strip().split(";")

            if data[1] == username:
                return data


def change_password(username, new_password):
    new_password = hashlib.md5(new_password.encode()).hexdigest()

    lines = []

    with open(CREDENTIALS_FILE, "r") as file:
        for line in file:
            data = line.strip().split(";")

            if data[1] == username:
                data[2] = new_password

            lines.append(";".join(data))

    with open(CREDENTIALS_FILE, "w") as file:
        for line in lines:
            file.write(line + "\n")
