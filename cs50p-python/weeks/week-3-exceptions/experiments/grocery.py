"""
grocery.py (The Silent Shopper)

Mission:
1. Create an empty list called `cart` to store groceries.
2. Use an infinite loop to repeatedly ask the user: "Item: ".
3. If the user types a number instead of a word (e.g., "123"), catch the `ValueError`, but use the `pass` keyword to silently ignore it and ask again without printing any error message. (Note: input() always returns a string, so you'll need to manually try converting it to a float/int to check if it's a number!)
4. If they type a valid word, append it to the `cart` list.
5. The loop should only end when the user presses `Ctrl-D` on their keyboard (which triggers an `EOFError`).
6. Catch the `EOFError`, print a newline, print "Your cart:", and then loop through and print every item in their cart. 

Starter Code:
def main():
    # Your code goes here

if __name__ == "__main__":
    main()
"""                                             
def main():
    cart = []
    try:
        while True:
            item = input("Enter item name: ")
            try:
                item = float(item)
            except ValueError:
                cart.append(item)
            else:
                pass
           
    except EOFError:
        print()
        print(f"Your Cart: {cart}")


if __name__ == "__main__":
    main()

        
    