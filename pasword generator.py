import string
import random
# Lowercase alphabets
letters = list(string.ascii_lowercase)
#print(f"Lowercase list: {letters}\n")
letters = list(string.ascii_uppercase)
#print(f"Uppercase list: {letters}\n")
symbols = list(string.punctuation)
#print(f"Punctuation list: {symbols}\n")
digits = list(string.digits)
#print(f"Digits list: {symbols}\n")
user_letter = int(input("how many letter: "))
user_symbol = int(input("how many symbol: "))
user_digits = int(input("how many digits:"))
password_list = []
password = ""
for i in range(user_letter):
    password_list.append(random.choice(letters))
for i in range(user_symbol):
    password_list.append(random.choice(symbols))
for i in range(user_symbol):
    password_list.append(random.choice(digits))
random.shuffle(password_list)
print(password_list)
password =""
for char in password_list:
    password += char
print(password)




