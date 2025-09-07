import string

def generate_lower_letter():
    while True:
        lower_letter = string.ascii_lowercase
        for letter in lower_letter:
            yield letter

def generate_upper_letter():
    while True:
        upper_letter = string.ascii_uppercase
        for letter in upper_letter:
            yield letter

def generate_symbol():
    while True:
        symbols = string.punctuation
        for symbol in symbols:
            yield symbol
