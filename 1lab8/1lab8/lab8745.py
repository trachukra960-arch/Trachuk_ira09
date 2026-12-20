import os

# Вибір з поточного каталогу лише файлів (без папок)
files = [name for name in os.listdir() if os.path.isfile(name)]
print(files)