import re


def print_user_and_company(file_name):
    # Пошук імені користувача та компанії в кожному рядку файлу
    result = []
    with open(file_name) as file:
        for line in file:
            result += re.findall(r"([\w.]+)@(\w+)\.", line)
    print(result)


file_name = input()
print_user_and_company(file_name)