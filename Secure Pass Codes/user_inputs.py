import string

def ask_user():
    my_bul = ["y", "n"]
    password_name = input("Please Enter the name for password to i can save it for you:\n =>")

    while True:
        try:
            password_length = int(input("Please Enter length of your password:\n =>"))
            break
        except ValueError:
            print("Invalid input, enter integer")

    while True:
        password_lower = input("do you want lower letter in your password? (y/n) \n =>").lower()
        if password_lower in my_bul:
            break
        else:
            print("invalid!, please Enter (y/n).")

    while True:
        try:
            password_lower_number = int(input("number of lower letter you want: \n =>"))
            break
        except ValueError:
            print("Invalid input, enter integer")

    while True:
        password_upper = input("do you want upper letter in your password? (y/n) \n =>").lower()
        if password_upper in my_bul:
            break
        else:
            print("invalid!, please Enter (y/n).")

    while True:
        try:
            password_upper_number = int(input("number of upper letter you want: \n =>"))
            break
        except ValueError:
            print("Invalid input, enter integer")

    while True:
        password_symbol = input(f"do you want symbol in your password? sample= [{string.punctuation}] (y/n) \n =>").lower()
        if password_symbol in my_bul:
            break
        else:
            print("invalid!, please Enter (y/n).")

    while True:
        try:
            password_symbol_number = int(input("number of symbol you want: \n =>"))
            break
        except ValueError:
            print("Invalid input")

    has_lower = password_lower == 'y'
    has_upper = password_upper == 'y'
    has_symbol = password_symbol == 'y'

    user_choices = {
        "password_name" : password_name,
        "length" : password_length,
        "lower" : has_lower,
        "lower_number" : password_lower_number,
        "upper" : has_upper,
        "upper_number" : password_upper_number,
        "symbol" : has_symbol,
        "symbol_number" : password_symbol_number
    }

    return user_choices

if __name__ == "__main__":
    ask_user()
