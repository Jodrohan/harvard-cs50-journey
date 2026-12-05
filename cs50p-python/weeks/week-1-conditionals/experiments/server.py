"""
Task: The Server Router

Write a script that prompts the user for an HTTP status code (as an integer).
Use Python 3.10's `match...case` syntax (do NOT use if/elif/else) to print the 
corresponding status message:

- 200 -> "OK"
- 400 -> "Bad Request"
- 401 -> "Unauthorized"
- 403 -> "Forbidden"
- 404 -> "Not Found"
- Any other number -> "Unknown Status"

Example Usage:
    Status: 404
    Output: Not Found
"""

def main():
    number = int(input("Enter number: "))
    match number:
        case 200:
            print("OK")
        case 400:
            print("Bad Request")
        case 401:
            print("Unauthorized")
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case _:
            print("Unknown Status")



if __name__ == "__main__":
    main()
    