"""
Task: The Smart Thermostat

Write a script that prompts the user for two inputs: 
1. The current temperature (as an integer).
2. The time of day (either "day" or "night").

Based on these inputs, print the exact system status:
- If the temperature is strictly below 60 and it is "night", print "Heating ON High".
- If the temperature is strictly below 60 and it is "day", print "Heating ON Low".
- If the temperature is exactly 60 up to 75 (inclusive), regardless of the time, print "Standby".
- If the temperature is strictly above 75, print "AC ON".

Example Usage:
    Temperature: 55
    Time: night
    Output: Heating ON High
"""

def main():

    t = int(input("Enter current temperature: "))
    c = input("Day or Night: ").lower()
    
    if t < 60 and c == "night":
        print("Heating ON High")
    
    elif t < 60 and c == "day":
        print("Heating ON Low")

    elif 60 <= t <= 75:
        print("Standby")
    
    else:
        print("AC ON")

if __name__ == "__main__":
    main()
