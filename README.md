# Python Password Generator

A command-line password generator built with Python as a learning project. Choose how many lowercase letters, symbols, and digits to include, and the program randomly selects and shuffles the characters.

## Features

- Customize the number of lowercase letters, symbols, and digits.
- Select characters using `random.choice()`.
- Shuffle the character list using `random.shuffle()`.
- Display the resulting password in the terminal.

## Requirements

- Python 3 installed.
- Git if you want to clone the repository.

No third-party Python packages are required. The project uses the Python standard library.

## How to run

1. Clone the repository:

   ```bash
   git clone https://github.com/OliverAraujo/Password_Generator.git
   cd Password_Generator
   ```

2. Run the generator script. Replace `your_script.py` with the name of the Python file you uploaded:

   ```bash
   python your_script.py
   ```

   On systems that use `python3`, run `python3 your_script.py` instead.

3. Enter the desired character counts when prompted. Use non-negative whole numbers, with a total of at least one character to produce a non-empty password.

## Example

```text
Welcome to the PyPassword Generator!
How many letters would you like in your password?
4
How many symbols would you like in your password?
2
How many numbers would you like in your password?
2
Your password is: t7@a2!mz
```

This is an illustrative output. The generated password may differ each time.

## How it works

1. Read the requested quantities with `input()` and convert them with `int()`.
2. Use three `for` loops to select letters, symbols, and digits.
3. Add each selected character to a list with `append()`.
4. Shuffle the list to mix the character categories.
5. Convert the list into a string with `''.join()` and print the result.

## Concepts practiced

- Variables and data types
- Lists and list methods
- User input and integer conversion
- Repetition with `for` and `range()`
- The `random` module
- String joining and f-strings

## Educational scope

This project practices Python fundamentals. It uses the pseudorandom `random` module, which is not suitable for generating passwords for real account credentials.

## Author

Developed by [Oliver Araújo](https://github.com/OliverAraujo) as part of his Python studies.
