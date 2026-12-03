import random

import string

def generade_code (length=12):
    charaters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(charaters) for i in range (length))
    return password
def main():
    print("---Generate password---")
    try:
        length = int(input("Введите длину пароля: "))
        new_password = generade_code(length)

        print(f"Ваш пароль: {new_password}")
    except ValueError:
        print("Ошибка: нужно ввести число")

if __name__ == "__main__":
    main()