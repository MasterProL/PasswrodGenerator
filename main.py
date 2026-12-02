# Import Libraries For Random Password Generator

import random
import string




# Main Function 


def generate_password(length,numbers,special_chars=True):
    letters = string.ascii_letters
    digits = string.digits
    special =  string.punctuation

    chars = letters
    if numbers:
        chars += digits
    if special_chars:
        chars += special

    password = ""
    meets_criteria = False
    has_number = False
    has_special = False


    while not meets_criteria or len(password) < length:
        new_char = random.choice(chars)    
        password += new_char

        if new_char in digits:
            has_number = True
        elif new_char in special:
            has_special = True


        meets_criteria = True

        if numbers:
            meets_criteria = has_number
        if special_chars:
            meets_criteria = has_special and meets_criteria



    return password        






# For User to Type Down  (Length, Special Characters/Symbols, Number)

pwd_length = int(input("Enter the number of length for password: "))
pwd_special_chars = input("Do you wanna have a special symbols/characters (y/n): ").lower() == "y"
pwd_num = input("Do you wanna have numbers (y/n): ").lower() == "y"
pwd = generate_password(pwd_length, pwd_num , pwd_special_chars )


print("The generated password: ", pwd)
