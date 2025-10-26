import sys
from pathlib import Path
from colorama import init, Fore, Style

def display_directory_structure(directory_path: Path, prefix: str = ''):
    # Отримуємо вміст директорії та сортуємо для послідовного виводу
    try:
        # .iterdir() може кинути PermissionError
        contents = sorted(list(directory_path.iterdir()))
    except PermissionError:
        print(f"{prefix}{Fore.RED}Не вдалося отримати доступ до директорії: {directory_path.name}{Style.RESET_ALL}")
        return

    # Готуємо маркери для елементів списку
    pointers = [Fore.CYAN + '┣━━ ' for _ in range(len(contents) - 1)] + [Fore.CYAN + '┗━━ ']

    for pointer, path in zip(pointers, contents):
        if path.is_dir():
            # Виводимо назву директорії синім кольором
            print(f"{prefix}{pointer}{Fore.BLUE}{path.name}{Style.RESET_ALL}")
            # Для рекурсивного виклику визначаємо, чи це останній елемент
            extension = '    ' if pointer == Fore.CYAN + '┗━━ ' else '┃   '
            display_directory_structure(path, prefix=prefix + extension)
        elif path.is_file():
            # Виводимо назву файлу зеленим кольором
            print(f"{prefix}{pointer}{Fore.GREEN}{path.name}{Style.RESET_ALL}")

def main():
    # Ініціалізуємо colorama для коректної роботи кольорів
    init(autoreset=True)

    # Перевірка, чи було передано аргумент командного рядка
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: Не вказано шлях до директорії.")
        print(f"Використання: python {sys.argv[0]} /шлях/до/вашої/директорії")
        return

    # Створюємо об'єкт Path з переданого аргументу
    root_path = Path(sys.argv[1])

    # Перевірка, чи існує вказаний шлях
    if not root_path.exists():
        print(f"{Fore.RED}Помилка: Шлях '{root_path}' не існує.")
        return

    # Перевірка, чи є вказаний шлях директорією
    if not root_path.is_dir():
        print(f"{Fore.RED}Помилка: Шлях '{root_path}' не є директорією.")
        return

    # Виводимо назву кореневої директорії та запускаємо рекурсивний обхід
    print(f"{Fore.YELLOW}Структура директорії '{root_path}':{Style.RESET_ALL}")
    print(f"{Fore.BLUE}📦 {root_path.name}{Style.RESET_ALL}")
    display_directory_structure(root_path)

if __name__ == "__main__":
    main()
