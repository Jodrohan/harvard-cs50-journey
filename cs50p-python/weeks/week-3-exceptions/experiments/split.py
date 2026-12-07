"""
split.py (The Reckless Splitter)

Mission:
1. Ask the user for the "Total Bill: " and convert it to a float.
2. Ask the user for "Number of People: " and convert it to an integer.
3. Calculate the split by dividing the total bill by the number of people.
4. Print the final amount per person: "Each person owes: $[amount]"
5. If the user types text instead of numbers for either input, catch the `ValueError` and print: "Error: Please enter numbers only."
6. If the user types '0' for the number of people, catch the `ZeroDivisionError` and print: "Error: Cannot divide by zero people."

Starter Code:
def main():
    # Your code goes here


"""
def main():
    while True:
        total = input("Total Bill: ")
        people = input("Number of Candidates: ")

        try:
            total = float(total)
        except ValueError:
            print("Error: Please enter numbers only. ")
            continue
        
        try:

            people = int(people)
        except ZeroDivisionError:
            print("Error: Cannot divide by zero people.")
            continue

            split = total/people

        else:
            print(f"Each person owes: ${split}")
            break



if __name__ == "__main__":
    main()