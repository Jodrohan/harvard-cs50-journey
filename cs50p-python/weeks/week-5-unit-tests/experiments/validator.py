"""
The Username Validator

Write a Python function named is_valid_username(username) that takes a string
and returns True if it meets all platform rules, or False otherwise.

Constraints:
- Length must be between 4 and 15 characters inclusive.
- Must start with an English letter (a-z or A-Z).
- May only contain letters, digits, and underscores (_). No spaces or symbols.
- Cannot end with an underscore (_).
- Cannot contain consecutive underscores (__).
- Must return False (never crash) on an empty string.

"""


def main():

    username = input("Enter Username: ")
    result = is_valid_username(username)
    print(result)


def is_valid_username(username):
    length = len(username)
    if not 4 <= length <= 15:
        return False
    if not username[0].isalpha():
        return False
    if username.endswith("_"):
        return False
    if "__" in username:
        return False
    for i in username:
        if not i.isalnum() and i != "_":
            return False

    return True


if __name__ == "__main__":
    main()
