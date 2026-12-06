"""
diner.py

Mission:
1. Iterate through the provided 'menu' dictionary using a for loop.
2. Print each menu item and its price neatly (e.g., "Burger: $8.50").
3. Calculate the total cost if a customer ordered exactly one of every item on the menu.
4. Print the final total cost at the very end.

Starter Code:
def main():
    menu = {
        "Burger": 8.50,
        "Fries": 3.00,
        "Shake": 5.25,
        "Soda": 2.00
    }
    # Your code goes here

if __name__ == "__main__":
    main()
"""
def main():
    menu = {
        "Burger": 8.50,
        "Fries": 3.00,
        "Shake": 5.25,
        "Soda": 2.00
    }
    total_cost = 0
    for item, price in menu.items():
        
        print(item,price)
        total_cost += price
    
    print(f"Final Total Cost:{total_cost} ")


if __name__ == "__main__":
    main()