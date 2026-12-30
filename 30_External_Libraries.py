# External Libraries: code written by other people, installed with pip
# Standard library (json, csv, os): comes with Python, just import it
# External library (requests, pandas): install it first, then import it
# Find packages at https://pypi.org
#
# PART 1: Virtual environments
# Each project gets its own folder of libraries, so versions don't clash.
#   Create:              python -m venv .venv
#   Activate (Windows):  .venv\Scripts\Activate.ps1
#   Activate (Mac):      source .venv/bin/activate
#   Leave:               deactivate
#
# PART 2: pip commands (run these in the terminal, not in Python)
#   pip install requests            install the latest version
#   pip install requests==2.32.3    install an exact version
#   pip install --upgrade requests  update
#   pip uninstall requests          remove
#   pip list                        show what is installed
#   pip freeze > requirements.txt   save the exact versions
#   pip install -r requirements.txt install everything from that file
# Commit requirements.txt to git, but never the .venv folder.
# Check the spelling before installing: fake packages use similar names.
#
# This lesson needs:  pip install requests
from importlib.metadata import version

import requests
import json
# PART 3: Checking a version from Python
print("requests version:", version("requests"))

# PART 4: Using requests to call a web API (needs internet)
# Status codes: 200 OK, 404 not found, 500 server error
URL = "https://jsonplaceholder.typicode.com/todos/1"    # free practice API

try:
    # Always set a timeout, otherwise the program can wait forever
    response = requests.get(URL, timeout=10)
    response.raise_for_status()         # raises an error for 4xx and 5xx
    todo = response.json()              # turns the JSON reply into a dict
    print(response.status_code)
    print(todo["title"])
except requests.RequestException as error:
    print("Request failed:", error)
# 200
# delectus aut autem

# PART 5: Query parameters
# params builds the ?userId=1 part of the URL for you
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={"userId": 1},
        timeout=10,
    )
    response.raise_for_status()
    print(response.url)
    print(len(response.json()))
    with open("user.json", "w", encoding="utf-8") as file:
        json.dump(response.json(), file, indent=4)
except requests.RequestException as error:
    print("Request failed:", error)
# https://jsonplaceholder.typicode.com/posts?userId=1
# 10

# Other popular libraries:
#   pandas      tables and data analysis
#   matplotlib  charts
#   flask       small websites and APIs
#   pytest      testing (see 33_Unit_Testing.py)

# Practice: get https://jsonplaceholder.typicode.com/users and print
# each user's name and city (city is inside "address").
