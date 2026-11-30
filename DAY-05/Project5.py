# Password Generator
import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
           'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
           'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '+', '=']

print("Welcome to the password Generator")
nr_letters = int(input("How many letters do you want to enter??\n"))
nr_symbols = int(input("How many symbols do yuo want to enter??\n"))
nr_numbers = int(input("How many numbers do you want to enter??\n"))

#easy level
# password =""

# for char in range(1,nr_letters+1):
#     random_char = random.choice(letters)
#     password = password + random_char
    
# for char in range(1,nr_numbers+1):
#     random_char = random.choice(numbers)
#     password = password + random_char
    
# for char in range(1,nr_symbols+1):
#     random_char = random.choice(symbols)
#     password = password + random_char
    
# print(password)

# Difficult Level
password_new = []

for char in range(0,nr_numbers):
    password_new.append(random.choice(numbers))
    
for char in range(0,nr_symbols):
    password_new.append(random.choice(symbols))

for char in range(0,nr_letters):
    password_new.append(random.choice(letters))
    
print(password_new)
random.shuffle(password_new)
print(password_new)

password = ""
for char in password_new:
    password += char
    
print(f"Your password is: {password}")
    


