# Code-Challenge-Test-Suite

This project demonstrates a Test-Driven Development workflow for the Longest Palindromic Substring algorithm challenge.

## Project structure

- [lib/palindrome.py](lib/palindrome.py) contains the solution implementation.
- [lib/testing/test_palindrome.py](lib/testing/test_palindrome.py) contains the pytest test suite.
- [Pipfile](Pipfile) lists the pytest dependency.
- [pytest.ini](pytest.ini) configures pytest so the package can be imported from the project root.

## Setup

1. Install pytest.
   - If pip is available: `python -m pip install pytest`
   - In this environment, the system package also works: `sudo apt-get install -y python3-pytest`
2. Run the tests with:
   - `pytest -q`

## What the tests cover

The test suite includes:

- Basic examples such as `babad`, `cbbd`, `racecar`, and `aaaa`
- Edge cases such as empty strings, single characters, and no-palindrome cases
- Additional cases with repeated characters and mixed alphanumeric input

## Implementation notes

The function uses center expansion to find palindromes efficiently while remaining simple and easy to follow.
