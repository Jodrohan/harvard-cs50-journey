"""
The Fraction Parser

Write a Python function named parse_fraction(fraction) that takes a string
formatted as "X/Y" (like "3/4") and returns the result as an integer percentage (e.g., 75).

Constraints:
- If X or Y are not valid integers (e.g., "cat/dog"), strictly raise a ValueError.
- If X is greater than Y (e.g., "5/4"), strictly raise a ValueError.
- If Y is 0 (e.g., "4/0"), strictly raise a ZeroDivisionError.

Test Cases to pass (in test_calculator.py):
1. "3/4" -> 75
2. "1/4" -> 25
3. "cat/dog" -> Raises ValueError
4. "4/0" -> Raises ZeroDivisionError
5. "5/4" -> Raises ValueError
"""
