import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '+']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print("Welcome to the PyPassword Generator!")
#How many letters would you like in your password?
print("How many letters would you like in your password?")
input_letters = int(input())

#How many symbols would you like in your password?
print("How many symbols would you like in your password?")
input_symbols = int(input())

#How many numbers would you like in your password?
print("How many numbers would you like in your password?")
input_numbers = int(input())


password = []

for char in range(input_letters):
    password.append(random.choice(letters))

for char in range(input_symbols):
    password.append(random.choice(symbols))

for char in range(input_numbers):
    password.append(random.choice(numbers))

random.shuffle(password)
password = ''.join(password)
print(f"Your password is: {password}")
