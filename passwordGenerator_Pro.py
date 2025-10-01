import random
import string
import math

def generatePassword(length):
    password = ""
    
    poolUpperCase = string.ascii_uppercase
    poolLowerCase = string.ascii_lowercase
    poolDigits = string.digits
    poolPunctuation = string.punctuation

    password = random.choice(poolUpperCase) + random.choice(poolLowerCase) + random.choice(poolDigits) + random.choice(poolPunctuation)
    
    i = 4
    pool = poolUpperCase + poolLowerCase + poolDigits + poolPunctuation
    while i < length:
        password += random.choice(pool)
        i += 1

    password = ''.join(random.sample(password, len(password)))
    return password

def passwordEvaluate(password):
    numberCharacters = 94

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
            if passwordLength < 4:
                print("Try again, lenght must be more than 4 character")
                continue
            else:
                break
        except ValueError:
            print("Try again, lenght must be an integer")

    password = generatePassword(passwordLength)

    print(f"Here is your password : {password}")

    passwordEvaluate(password)

    loop = input("1 to generate a new password, any key to exit ")

    if loop != '1':
        print("Goodbye")
        break


