"""
pin.py (The Stubborn ATM)

Mission:
1. Prompt the user to enter a PIN.
2. Use an infinite loop (e.g., `while True:`) to keep asking them for the PIN.
3. Use a `try` block to convert their input into an integer.
4. If they type letters or symbols (like "abcd" or "four"), it will trigger a ValueError. Catch that specific error using `except ValueError:`, print "Invalid entry. Numbers only.", and let the loop spin again.
5. If they successfully enter a valid integer, print "PIN accepted" and terminate the loop.


"""

def main():
    while True:
        pin = input("Enter Pin: ")
        try:
            pin = int(pin)
        except ValueError:
            print("Invalid entry. Numbers only.")
            continue
        else:
            print("PIN accepted")
            break


if __name__ == "__main__":
    main()