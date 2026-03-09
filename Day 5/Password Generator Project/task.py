import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# pypassword = ""
# for char in range(0,nr_letters):
#     pypassword +=random.choice(letters)
# for char in range(0,nr_symbols):
#     pypassword +=random.choice(symbols)
# for char in range(0,nr_numbers):
#     pypassword +=random.choice(numbers)
#
# print(pypassword)
pypassword_list = []
for char in range(0,nr_letters):
    pypassword_list.append(random.choice(letters))
for char in range(0,nr_symbols):
    pypassword_list.append(random.choice(symbols))
for char in range(0,nr_numbers):
    pypassword_list.append(random.choice(numbers))
print(f"Before shuffling:{pypassword_list}")

random.shuffle(pypassword_list)
print(f"After shuffling:{pypassword_list}")

password = ""
for char in pypassword_list:
    password += char

print(f"Generated random password:{password}")

