"""
Implement `convert_time(s: str) -> str` to convert a 12-hour work shift
into 24-hour format (`HH:MM to HH:MM`).

Rules:
- Accepted formats:
    - "9:00 AM to 5:00 PM" -> "09:00 to 17:00"
    - "9 AM to 5 PM"       -> "09:00 to 17:00"
    - "9:00 AM to 5 PM"    -> "09:00 to 17:00"
    - "10:30 PM to 8 AM"   -> "22:30 to 08:00"
- Hours must be 1–12, optional minutes must be 2 digits (00–59),
  meridiem must be uppercase AM or PM, separated by " to ".
- Edge cases: 12 AM -> 00:xx (midnight), 12 PM -> 12:xx (noon).
- Pad single-digit hours with a leading zero (e.g., "09:00", not "9:00").
- Raise `ValueError` if the format is invalid or any time is out of range.

CLI (`main()`):
- Prompt the user with `"Hours: "`.
- Call `convert_time()` and print the converted 24-hour time
  (or catch `ValueError` and print an error message).

"""
