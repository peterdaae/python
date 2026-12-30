"""Read a username and password and show the password masked."""

from getpass import getpass


def mask(password: str, symbol: str = "*") -> str:
    return symbol * len(password)


def main() -> None:
    username = input("Username: ")
    password = getpass("Password: ")
    print(f"Hi {username}. Your password is {mask(password)} ({len(password)} characters)")


if __name__ == "__main__":
    main()
