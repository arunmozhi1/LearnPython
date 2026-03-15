import random

LETTERS = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
NUMBERS = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
SYMBOLS = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

class PasswordGenerator():
    def __init__(self):
        print("Welcome to the PyPassword Generator!")
        self.nr_letters = random.randint(8,10)
        self.nr_symbols = random.randint(2,4)
        self.nr_numbers = random.randint(2,4)
        self.secret = ''
    
    def define_password_length(self):
        self.nr_letters = int(input(f"Letters you would like in your password?\t\t:"))
        self.nr_symbols = int(input(f"Symbols you would like in your password?\t\t:"))
        self.nr_numbers = int(input(f"Numbers you would like in your password?\t\t:"))
    
    def generate_password(self):
        self.secret = [random.choice(LETTERS) for i in range(self.nr_letters)] + [random.choice(SYMBOLS) for j in range(self.nr_symbols)] + [random.choice(NUMBERS) for k in range(self.nr_numbers)]
        random.shuffle(self.secret)
        self.secret = "".join(self.secret)
        return self.secret

    def shuffle_password(self):
        self.secret_array = list(self.secret)
        random.shuffle(self.secret_array)
        self.secret = "".join(self.secret_array)
        return self.secret
