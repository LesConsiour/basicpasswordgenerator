import string
import random

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

let = int(input('How many letters would you like?'))
num = int(input('How many numbers would you like?'))
sym = int(input('How many symbols would you like?'))

def myloop():
        password = []
        for letter in range(let):
            password.append(random.choice(letters))
        for number in range(num):
            password.append(random.choice(numbers))
        for symbol in range(sym):
            password.append(random.choice(symbols))

        if password != []:
            random.shuffle(password)
            password = ''.join(password)
            print(password)


myloop()
