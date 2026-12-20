# Читання кількості днів і послідовності робочих та неробочих днів
with open("input.txt") as input_file:
    days_count = int(input_file.readline())
    days = input_file.readline().replace(" ", "").strip()

# Робочі дні між нулями утворюють тиждень: розбиття рядка за нулями
weeks = [len(week) for week in days.split("0") if week]

# Запис кількості тижнів та кількості робочих днів у кожному тижні
with open("output.txt", "w") as output_file:
    output_file.write(f"{len(weeks)}\n")
    output_file.write("".join(str(week) for week in weeks))