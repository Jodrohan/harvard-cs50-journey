"""
Task: The Relentless ATM

Write a script that prompts the user to "Enter a 4-digit PIN: ".
Use a `while` loop to continuously ask the user for their PIN until they 
provide a valid one.

Rules for a valid PIN:
1. It must be exactly 4 characters long.
2. It must contain ONLY numbers (hint: look up string methods for digits).

If the user enters an invalid PIN (like "123", "abcd", or "12345"), 
the loop should repeat and prompt them again.
If they enter a valid PIN, the loop should break and print "Access Granted".

Example:
    Enter a 4-digit PIN: 12
    Enter a 4-digit PIN: pass
    Enter a 4-digit PIN: 1234
    Access Granted
"""

def main():

    while True:

        pin = input("Enter Pin: ")

        if check_pin(pin):

            print("Access Granted")
            break

def check_pin(pin):


    return len(pin) == 4 and pin.isdigit()

    
if __name__ == "__main__":
    main()