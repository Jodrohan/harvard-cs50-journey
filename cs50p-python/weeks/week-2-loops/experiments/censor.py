"""
Task: The Text Censor

Write a script that prompts the user for a phrase.
Use a `for` loop to iterate through every single character in the string.
Print the exact same phrase back to the user, BUT replace every 
vowel (a, e, i, o, u) with an asterisk (*). 

Handle both uppercase and lowercase vowels!

Example:
    Phrase: Hello World
    Output: H*ll* W*rld
"""

def main():

    vowels = ["a", "e" , "i" , "o" , "u","A","E","I","O","U"]

    p = input("Enter Phrase: ")
    
    for i in p:
        if i in vowels:
            print("*", end = "")

        else:
            print(i,end = "")
            
    print()
    

if __name__ == "__main__":
    main()