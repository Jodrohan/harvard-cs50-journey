"""
tracker.py (Bitcoin Price Tracker)

Mission:
Build a command-line tool that queries the live CoinDesk API to calculate the current
cost of a specific number of Bitcoins. You will need to handle network requests, parse
nested JSON dictionaries, and format currency floats.

Requirements:
1. Command-Line Argument: Expect exactly one argument from `sys.argv`—the number of
   Bitcoins the user wants to buy (e.g., `python tracker.py 2.5`).
2. Input Validation:
   - If the user provides no arguments, use `sys.exit()` to print "Missing command-line argument".
   - If the argument cannot be converted to a `float`, use `sys.exit()` to print "Command-line argument is not a number".
3. Network Request: Use the `requests` library to GET the live Bitcoin Price Index from:
   https://api.coindesk.com/v1/bpi/currentprice.json
4. Network Error Handling: Catch a `requests.RequestException` in case the API goes
   down or your local network disconnects.
5. JSON Parsing: The API returns a messy, nested JSON dictionary. You must dig through
   the dictionary keys to extract the current USD price as a float.
6. Output Formatting: Multiply the live Bitcoin price by the user's float amount. Print
   the total cost formatted to 4 decimal places with a comma separator for thousands
   (e.g., `$37,817.3283`).


"""

import sys

import requests


def main():
    if len(sys.argv) < 2:
        sys.exit("Error: No argument provided.")

    if len(sys.argv) > 2:
        sys.exit("Error: More than one argument provided.")

    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Error: Quantity of Bitcoin must be a number.")

    print(f"Calculating the current cost of {n} bitcoins...")

    try:
        response = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd",
            timeout=10,
        )
        response.raise_for_status()
    except requests.RequestException as e:
        sys.exit(f"Error: Network Problem - {e}")

    data = response.json()
    price = data["bitcoin"]["usd"]
    total_cost = n * price

    print(f"${total_cost:,.4f}")


if __name__ == "__main__":
    main()
