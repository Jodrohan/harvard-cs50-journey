"""
tracker.py (The Crypto Hacker)

Mission:
1. Import the `requests` and `sys` modules.
2. Use `requests.get()` to ping the CoinDesk API: https://api.coindesk.com/v1/bpi/currentprice.json
3. Convert the response into a Python dictionary using `.json()`.
4. Navigate through the nested dictionary to extract the current Bitcoin price as a float. (Hint: You will need to dig through multiple keys like "bpi" and "USD" to find the exact "rate_float" value).
5. Print the final amount formatted as currency with thousands separators and exactly two decimal places. Example output: "Current Bitcoin Price: $98,450.00"
6. Bonus: Wrap your API call in a `try/except requests.RequestException` block just in case the computer loses internet connection.

Starter Code:
import requests
import sys

def main():
    # Your code goes here

if __name__ == "__main__":
    main()
"""