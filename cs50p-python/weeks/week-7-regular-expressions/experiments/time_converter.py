"""Convert 12-hour work shift strings (e.g., '9 AM to 5 PM') to 24-hour format."""

import re


def main():
    hours = input("Hours: ")
    try:
        conversion = convert_time(hours)
        print(conversion)
    except ValueError:
        print("Error: Invalid input")


def convert_time(hours: str) -> str:
    search = re.search(
        r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$",
        hours,
    )
    if not search:
        raise ValueError("Error: Invalid format")
    start_hour, start_minute, start_period, end_hour, end_minute, end_period = (
        search.groups()
    )
    if start_minute is None:
        start_minute = 0
    if end_minute is None:
        end_minute = 0
    start_hour, start_minute, end_hour, end_minute = (
        int(start_hour),
        int(start_minute),
        int(end_hour),
        int(end_minute),
    )
    if not 1 <= start_hour <= 12 or not 1 <= end_hour <= 12:
        raise ValueError("Error: Invalid input")

    if not 0 <= start_minute <= 59 or not 0 <= end_minute <= 59:
        raise ValueError("Error: Invalid input")

    if start_period == "AM" and start_hour == 12:
        start_hour = 0
    elif start_period == "PM" and start_hour != 12:
        start_hour += 12

    if end_period == "AM" and end_hour == 12:
        end_hour = 0
    elif end_period == "PM" and end_hour != 12:
        end_hour += 12

    return f"{start_hour:02}:{start_minute:02} to {end_hour:02}:{end_minute:02}"


if __name__ == "__main__":
    main()
