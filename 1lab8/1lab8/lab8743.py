import re

password = input()

# Перевірка довжини та наявності всіх потрібних груп символів
if (
    8 <= len(password) <= 12
    and re.search("[a-z]", password)
    and re.search("[A-Z]", password)
    and re.search("[0-9]", password)
    and re.search("[$#@]", password)
):
    print("Valid")
else:
    print("Invalid")