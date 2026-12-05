"""
Task: The Leap Year Time Traveler

Write a script that prompts the user for a year (as an integer).
Determine if the given year is a leap year based on these exact rules:
1. A year is a leap year if it is perfectly divisible by 4.
2. EXCEPT: If it is perfectly divisible by 100, it is NOT a leap year.
3. UNLESS: It is also perfectly divisible by 400, in which case it IS a leap year.

Print "Leap Year" if it is, and "Not a Leap Year" if it isn't.

Examples:
    Year: 1900
    Output: Not a Leap Year

    Year: 2000
    Output: Leap Year

    Year: 2024
    Output: Leap Year
"""

def main():

    y = int(input("Year: "))
    if leap_year(y):
        print("Leap year")
    else:
        print("Not a Leap year")


def leap_year(y):

    if y % 400 == 0:
        return True   

    if y % 100 == 0:
        return False

    return y % 4 == 0
       

if __name__ == "__main__":
    main()