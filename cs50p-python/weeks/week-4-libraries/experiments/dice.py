"""
dice.py (The Loaded Dice)

Mission:
1. Import the `sys` and `random` modules.
2. Check the length of `sys.argv`.
3. If the user types `python dice.py` (no number), use `sys.exit("Error: Missing dice sides")`.
4. If they type `python dice.py 6 10` (too many arguments), use `sys.exit("Error: Too many arguments")`.
5. If the length is exactly right, grab the number from `sys.argv[1]`, convert it to an integer, and save it to a variable called `sides`. 
   (Bonus: Wrap this conversion in a try/except ValueError block in case they type a word instead of a number, and sys.exit() if they do!)
6. Use `random.randint(1, sides)` to roll the dice, and print "You rolled a: [result]".

Starter Code:
import sys
import random

def main():
    # Your code goes here

if __name__ == "__main__":
    main()
"""
import random
import sys


def  main():

    try:
        number_of_sides = sys.argv[1]
    except IndexError:
        sys.exit("Error: Missing argument")



    length = len(sys.argv)

    if length > 2:
        sys.exit("Error: Too many arguments")
    else:
        try:
            sides = int(number_of_sides)
        except ValueError:
            sys.exit()
        else:
            roll = random.randint(1,sides)
            print(f"You rolled a {roll}")

if __name__ == "__main__":
    main()