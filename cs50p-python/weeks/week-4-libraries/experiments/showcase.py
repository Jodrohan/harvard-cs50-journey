"""
GitHub Showcase (showcase.py)

Implement a command-line program that:
1. Expects exactly one command-line argument: a GitHub username (e.g., Jodrohan).
   - If the argument count is incorrect, exit via sys.exit with a clear error message.
2. Uses the 'requests' library to fetch the user's public repositories via the GitHub API:
   - Endpoint: https://api.github.com/users/{username}/repos
3. Uses a try-except block to gracefully handle network errors or invalid usernames (like a 404 status code). 
4. Parses the returned JSON data to find the total number of public repositories the user has.
5. Uses the 'random' module to select exactly one repository from that list at random.
6. Uses the 'pyfiglet' library to print the GitHub username in a large ASCII art font, followed by standard print statements displaying:
   - The total number of public repos.
   - The randomly selected repo's name.
   - The randomly selected repo's URL.
"""
import random
import sys

import pyfiglet
import requests


def main():

    try:
      username = sys.argv[1]
    except IndexError:
        sys.exit("Missing command line argument")
    else:
        try:
            response = requests.get(f"https://api.github.com/users/{username}/repos")
            response.raise_for_status()
            
        except requests.RequestException:
            sys.exit("Failed to connect to the API")

        else:
            repos = response.json()
            count = len(repos)
            if count == 0:
                sys.exit("User has 0 repositories available.")
            else:

                selected_repo = random.choice(repos)
                repo_name = selected_repo["name"]
                repo_url = selected_repo["html_url"]
                ascii_art = pyfiglet.figlet_format(username)

                print(ascii_art)
                print(f"Total Public Repositories: {count}")
                print(f"Checkout this random repo: {repo_name}")
                print(f"Link: {repo_url}")

if __name__ == "__main__":
    main()