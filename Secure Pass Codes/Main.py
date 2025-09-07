import random

from user_inputs import ask_user
from generators import generate_symbol, generate_lower_letter, generate_upper_letter

print("welcome to secure password Generator")


def pass_creator():
    password = []
    user_options = ask_user()

    if user_options["lower"]:
        lower_gen = generate_lower_letter()
        for _ in range(user_options["lower_number"]):
            password.append(next(lower_gen))


    if user_options["upper"]:
        upper_gen = generate_upper_letter()
        for _ in range(user_options["upper_number"]):
            password.append(next(upper_gen))


    if user_options["symbol"]:
        symbol_gen = generate_symbol()
        for _ in range(user_options["symbol_number"]):
            password.append(next(symbol_gen))

    random.shuffle(password)
    final_password = "".join(password)

    return final_password

if __name__ == "__main__":
    print(pass_creator())
