import random
import string
import math

def generatePassword(length, includeMaiusc, includeMinusc, includeNumbers, includeSymbol):
    i = 0
    password = ""

    pool = ""

    if includeMaiusc == "1":
        pool += string.ascii_uppercase
    if includeMinusc == "1":
        pool += string.ascii_lowercase
    if includeNumbers == "1":
        pool += string.digits
    if includeSymbol == "1":
        pool += string.punctuation
    
    while i < length:
        password += str(random.choice(pool))
        i += 1

    return password

def passwordEvaluate(password, includeMaiusc, includeMinusc, includeNumbers, includeSymbol):
    numberCharacters = 0

    if includeMaiusc == "1":
        numberCharacters += 26
    if includeMinusc == "1":
        numberCharacters += 26
    if includeNumbers == "1":
        numberCharacters += 10
    if includeSymbol == "1":
        numberCharacters += 32

    entropy = len(password) * math.log2(numberCharacters)

    if entropy < 28:
        print("Your password is very weak")
    elif entropy >= 28 and entropy < 35:
        print("Your password is weak")
    elif entropy >= 35 and entropy < 59:
        print("Your password is average")
    elif entropy >= 59 and entropy < 127:
        print("Your password is strong")
    elif entropy >= 128:
        print("Your password is very strong")


while True:

    while True:

        try:
            passwordLength = int(input("How many characters for your password? "))
            if passwordLength <= 0:
                print("Try again, lenght must be more than 0 character")
                continue
            else:
                break
        except ValueError:
            print("Try again, lenght must be an integer")

    while True:
        includeMaiusc = input("1 to include capital letters, any key to not include it ")
        includeMinusc = input("1 to include lowercase letters, any key to not include it ")
        includeNumbers = input("1 to include numbers, any key to not include it ")
        includeSymbol = input("1 to include symbols, any key to not include it ")

        if includeMaiusc != '1' and includeMinusc != '1' and includeNumbers != '1' and includeSymbol != '1':
            print("You have to select at least 1 setting")
            continue
        else:
            break

    password = generatePassword(passwordLength, includeMaiusc, includeMinusc, includeNumbers, includeSymbol)

    print(f"Here is your password : {password}")

    passwordEvaluate(password, includeMaiusc, includeMinusc, includeNumbers, includeSymbol)

    loop = input("1 to generate a new password, any key to exit ")

    if loop != '1':
        print("Goodbye")
        break


