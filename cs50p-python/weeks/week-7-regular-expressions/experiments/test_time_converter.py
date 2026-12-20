"""
Test cases to cover in `test_time_converter.py`:
1. Standard formats with, without, and mixed minutes
   (`"9:00 AM to 5:00 PM"`, `"9 AM to 5 PM"`, `"9 AM to 5:30 PM"`).
2. Overnight, midnight, and noon edge cases
   (`"10:30 PM to 8 AM"`, `"12 AM to 12 PM"`, `"12:00 PM to 12:00 AM"`).
3. Out-of-range hours and minutes raising `ValueError`
   (`"13:00 PM to 5:00 PM"`, `"0 AM to 5 PM"`, `"9:60 AM to 5:00 PM"`).
4. Bad formatting and extra text/spaces raising `ValueError`
   (`"9 AM - 5 PM"`, `"9:0 AM to 5:00 PM"`, `"cat"`, `" 9 AM to 5 PM"`).
"""
