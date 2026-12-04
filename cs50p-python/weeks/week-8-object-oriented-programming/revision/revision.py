'''Task: Write a function is_palindrome(s: str) -> bool that returns True if a string is a palindrome and False otherwise. 
It must ignore spaces, punctuation, and capitalization.

Constraint: not use regular expressions (re module). Rely solely on built-in string methods.'''


def main():
    string = input("Enter string: ").strip().lower()
    if is_palindrome(string):
        print(f"{string}  is Palindrome")
    else:
        print(f"{string}  is not Palindrome")

def is_palindrome(s):
    cleaned_str = ""
    for char in s:
        if char.isalnum():
            cleaned_str += char
    return cleaned_str == cleaned_str[::-1]

if __name__ == "__main__":
    main()
